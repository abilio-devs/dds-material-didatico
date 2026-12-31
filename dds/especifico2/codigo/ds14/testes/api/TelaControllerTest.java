package helpdesk;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.forwardedUrl;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

/** Quem ainda não entrou precisa receber a página, senão nunca vê onde entrar. */
@WebMvcTest({TelaController.class, SaudeController.class})
@Import(Seguranca.class)
class TelaControllerTest {
    @Autowired
    private MockMvc api;
    @MockitoBean
    private Contas contas;

    @ParameterizedTest
    @ValueSource(strings = {"/novo", "/privacidade", "/relatorio", "/chamados/41"})
    void recarregarEmQualquerTelaFunciona(String endereco) throws Exception {
        api.perform(get(endereco)).andExpect(status().isOk()).andExpect(forwardedUrl("/index.html"));
    }

    @Test
    void aSaudeNaoPedeSenha() throws Exception {
        api.perform(get("/api/saude")).andExpect(status().isOk()).andExpect(jsonPath("$.versao").exists());
    }

    @Test
    void osDadosContinuamFechados() throws Exception {
        api.perform(get("/api/chamados")).andExpect(status().isUnauthorized());
        api.perform(get("/api/eu")).andExpect(status().isUnauthorized());
    }
}
