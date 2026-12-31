package helpdesk;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.csrf;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.time.LocalDateTime;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.dao.OptimisticLockingFailureException;
import org.springframework.http.MediaType;
import org.springframework.security.test.context.support.WithMockUser;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.ResultActions;

/** Testa só a tradução: endereço, código e JSON. As regras têm os próprios testes. */
@WebMvcTest(ChamadosController.class)
@Import(Seguranca.class)
@WithMockUser(username = "ana", roles = "SOLICITANTE")
class ChamadosControllerTest {
    private static final ChamadoResposta PROJETOR = new ChamadoResposta(41, "105", "O projetor não liga", "média",
            Situacao.ABERTO, LocalDateTime.parse("2027-09-28T10:00:00"), LocalDateTime.parse("2027-09-29T10:00:00"),
            false, "Ana", null);

    @Autowired
    private MockMvc api;
    @MockitoBean
    private Atendimento atendimento;
    @MockitoBean
    private Contas contas;

    private ResultActions abrir(String json) throws Exception {
        return api.perform(post("/api/chamados").with(csrf()).contentType(MediaType.APPLICATION_JSON).content(json));
    }

    @Test
    void listaEmJson() throws Exception {
        when(atendimento.listar("ana")).thenReturn(List.of(PROJETOR));
        api.perform(get("/api/chamados"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].venceEm").value("2027-09-29T10:00:00"))
                .andExpect(jsonPath("$[0].abertoPor").value("Ana"));
    }

    @Test
    void abreEDevolve201() throws Exception {
        when(atendimento.abrir(any(), eq("ana"))).thenReturn(PROJETOR);
        abrir("""
                {"sala": "105", "problema": "O projetor não liga", "salaInteira": false, "impede": true}
                """)
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.numero").value(41));
    }

    @Test
    void dizOMotivoDeCadaCampo() throws Exception {
        abrir("""
                {"problema": "oi", "salaInteira": false, "impede": true}
                """)
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.campos.sala").value("Escreva a sala, como Lab 2 ou 105"))
                .andExpect(jsonPath("$.campos.problema").value("Conte o que aconteceu, com 5 a 300 letras"))
                .andExpect(jsonPath("$.campos.impede").doesNotExist());
        verify(atendimento, never()).abrir(any(), any());
    }

    @Test
    void oQueNaoExisteDevolve404() throws Exception {
        when(atendimento.mostrar(900, "ana")).thenThrow(new ChamadoNaoExiste(900));
        api.perform(get("/api/chamados/900"))
                .andExpect(status().isNotFound())
                .andExpect(jsonPath("$.detail").value("O chamado 900 não existe."));
    }

    @Test
    @WithMockUser(username = "carla", roles = "TECNICO")
    void mudancaQueNaoCabeDevolve409() throws Exception {
        when(atendimento.assumir(41, "carla")).thenThrow(new MudancaInvalida("Este chamado não está mais esperando."));
        api.perform(post("/api/chamados/41/assumir").with(csrf()))
                .andExpect(status().isConflict())
                .andExpect(jsonPath("$.detail").value("Este chamado não está mais esperando."));
    }

    @Test
    @WithMockUser(username = "carla", roles = "TECNICO")
    void doisAoMesmoTempoTambem409() throws Exception {
        when(atendimento.assumir(41, "carla")).thenThrow(new OptimisticLockingFailureException("versão antiga"));
        api.perform(post("/api/chamados/41/assumir").with(csrf())).andExpect(status().isConflict());
    }
}
