package helpdesk;

import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.verifyNoInteractions;
import static org.mockito.Mockito.when;
import static org.springframework.security.test.web.servlet.request.SecurityMockMvcRequestPostProcessors.user;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.time.LocalDateTime;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

/** O combinado do relatório do mês. Os nomes das classes e dos campos fazem parte dele. */
@WebMvcTest(RelatoriosController.class)
@Import(Seguranca.class)
class RelatoriosTest {
    private static final String OUTUBRO = "/api/relatorios/salas?mes=2027-10";

    @Autowired
    private MockMvc api;
    @MockitoBean
    private Chamados chamados;
    @MockitoBean
    private Contas contas;

    @Test
    void aCoordenacaoRecebeAsSalasDoMesInteiro() throws Exception {
        LocalDateTime inicio = LocalDateTime.parse("2027-10-01T00:00:00");
        LocalDateTime fim = LocalDateTime.parse("2027-11-01T00:00:00");
        when(chamados.porSala(inicio, fim)).thenReturn(List.of(new SalaNoMes("Lab 2", 7, 3)));
        api.perform(get(OUTUBRO).with(user("davi").roles("COORDENACAO")))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].sala").value("Lab 2"))
                .andExpect(jsonPath("$[0].chamados").value(7))
                .andExpect(jsonPath("$[0].altas").value(3));
        verify(chamados).porSala(inicio, fim);
    }

    @ParameterizedTest
    @ValueSource(strings = {"SOLICITANTE", "TECNICO"})
    void osOutrosPapeisNaoRecebem(String papel) throws Exception {
        api.perform(get(OUTUBRO).with(user("alguem").roles(papel))).andExpect(status().isForbidden());
        verifyNoInteractions(chamados);
    }

    @Test
    void semEntrarNinguemRecebe() throws Exception {
        api.perform(get(OUTUBRO)).andExpect(status().isUnauthorized());
    }

    @ParameterizedTest
    @ValueSource(strings = {"?mes=2027-13", "?mes=outubro", ""})
    void mesQueNaoExisteERecusado(String fim) throws Exception {
        api.perform(get("/api/relatorios/salas" + fim).with(user("davi").roles("COORDENACAO")))
                .andExpect(status().isBadRequest());
    }
}
