package helpdesk;

import static org.hamcrest.Matchers.not;
import static org.hamcrest.Matchers.containsString;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.when;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.util.Optional;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.mock.web.MockHttpSession;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

/** Testa a porta: quem entra, quem não entra e o que a sessão guarda. */
@WebMvcTest(EuController.class)
@Import(Seguranca.class)
class SegurancaTest {
    private static final String SENHA = "bolo de milho quente";

    @Autowired
    private MockMvc api;
    @Autowired
    private PasswordEncoder embaralhador;
    @MockitoBean
    private Contas contas;

    @BeforeEach
    void aCarlaTemConta() {
        when(contas.findByUsuario("carla")).thenReturn(Optional.of(
                new Conta("carla", "Carla", embaralhador.encode(SENHA), Papel.TECNICO)));
    }

    private MockHttpSession entrar(String usuario, String senha, int esperado) throws Exception {
        return (MockHttpSession) api.perform(post("/api/entrar").with(csrf())
                        .param("usuario", usuario).param("senha", senha))
                .andExpect(status().is(esperado))
                .andReturn().getRequest().getSession(false);
    }

    @Test
    void semEntrarNinguemPassa() throws Exception {
        api.perform(get("/api/eu")).andExpect(status().isUnauthorized());
    }

    @Test
    void quemEntraEReconhecidoESemMostrarASenha() throws Exception {
        MockHttpSession sessao = entrar("carla", SENHA, 204);
        api.perform(get("/api/eu").session(sessao))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.nome").value("Carla"))
                .andExpect(jsonPath("$.papel").value("TECNICO"))
                .andExpect(content().string(not(containsString("bcrypt"))));
    }

    @Test
    void senhaErradaEContaInexistenteRecebemAMesmaResposta() throws Exception {
        entrar("carla", "bolo de laranja quente", 401);
        entrar("ninguem", SENHA, 401);
    }

    @Test
    void aMesmaSenhaDaEmbaralhadosDiferentes() {
        String primeira = embaralhador.encode(SENHA);
        String segunda = embaralhador.encode(SENHA);
        assertNotEquals(primeira, segunda);
        assertTrue(embaralhador.matches(SENHA, primeira));
        assertTrue(embaralhador.matches(SENHA, segunda));
        assertFalse(embaralhador.matches("outra frase qualquer", primeira));
    }

    // Faltam dois testes, e são seus:
    // 1. depois de sair, a sessão não vale mais;
    // 2. sem o código da tela, sem o with(csrf()), o envio é recusado com 403.
}
