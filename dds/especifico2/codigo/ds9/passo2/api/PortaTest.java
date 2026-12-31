package helpdesk;

import static org.mockito.Mockito.verifyNoInteractions;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.security.test.context.support.WithMockUser;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

/** Ataca a API com cada papel, sem passar pela tela. */
@WebMvcTest(ChamadosController.class)
@Import(Seguranca.class)
@WithMockUser(username = "ana", roles = "SOLICITANTE")
class PortaTest {
    @Autowired
    private MockMvc api;
    @MockitoBean
    private Atendimento atendimento;
    @MockitoBean
    private Contas contas;

    @ParameterizedTest
    @ValueSource(strings = {"assumir", "resolver"})
    void soAEquipeTecnicaAtende(String acao) throws Exception {
        api.perform(post("/api/chamados/41/" + acao).with(csrf())).andExpect(status().isForbidden());
        verifyNoInteractions(atendimento);
    }

    @Test
    @WithMockUser(username = "davi", roles = "COORDENACAO")
    void quemCoordenaAcompanhaMasNaoAtende() throws Exception {
        api.perform(get("/api/chamados")).andExpect(status().isOk());
        api.perform(post("/api/chamados/41/assumir").with(csrf())).andExpect(status().isForbidden());
    }
}
