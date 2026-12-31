package helpdesk;

import static org.mockito.Mockito.when;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.header;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.net.URI;
import java.util.Optional;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.ResultActions;

/** A porta inteira: errar cinco vezes fecha, e a resposta não conta se a conta existe. */
@WebMvcTest(EuController.class)
@Import(Seguranca.class)
class PortaDasTentativasTest {
    private static final String SENHA = "pamonha quente na feira";

    @Autowired
    private MockMvc api;
    @Autowired
    private PasswordEncoder embaralhador;
    @MockitoBean
    private Contas contas;

    private ResultActions entrar(String usuario, String senha) throws Exception {
        return api.perform(post("/api/entrar").with(csrf()).param("usuario", usuario).param("senha", senha));
    }

    @Test
    void depoisDeCincoErrosNemASenhaCertaPassaNaHora() throws Exception {
        when(contas.findByUsuario("bia")).thenReturn(Optional.of(
                new Conta("bia", "Bia", embaralhador.encode(SENHA), Papel.SOLICITANTE)));
        for (int i = 0; i < 5; i++) {
            entrar("bia", "chute " + i).andExpect(status().isUnauthorized());
        }
        entrar("bia", SENHA)
                .andExpect(status().isTooManyRequests())
                .andExpect(header().exists("Retry-After"))
                .andExpect(jsonPath("$.detail").value("Muitas tentativas. Espere 1 min e tente de novo, ou fale com a equipe."));
    }

    @Test
    void contaQueNaoExisteEsperaDoMesmoJeito() throws Exception {
        for (int i = 0; i < 5; i++) {
            entrar("fantasma", "chute " + i).andExpect(status().isUnauthorized());
        }
        entrar("fantasma", "chute").andExpect(status().isTooManyRequests());
        api.perform(post(URI.create("/api/%65ntrar")).with(csrf()).param("usuario", "fantasma").param("senha", "chute"))
                .andExpect(status().isTooManyRequests());
    }

    @Test
    void quemAcertaNoQuartoErroEntraEZera() throws Exception {
        when(contas.findByUsuario("caio")).thenReturn(Optional.of(
                new Conta("caio", "Caio", embaralhador.encode(SENHA), Papel.SOLICITANTE)));
        for (int rodada = 0; rodada < 2; rodada++) {
            for (int i = 0; i < 4; i++) {
                entrar("caio", "chute " + i).andExpect(status().isUnauthorized());
            }
            entrar("caio", SENHA).andExpect(status().isNoContent());
        }
    }
}
