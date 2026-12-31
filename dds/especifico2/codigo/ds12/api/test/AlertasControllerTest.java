package helpdesk;

import static org.junit.jupiter.api.Assertions.assertNull;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doThrow;
import static org.mockito.Mockito.verifyNoInteractions;
import static org.mockito.Mockito.when;
import static org.springframework.http.MediaType.APPLICATION_JSON;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.header;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.util.Optional;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.context.annotation.Import;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.ResultActions;

/** Testa a porta dos aparelhos, com as duas portas ligadas. */
@WebMvcTest({AlertasController.class, EuController.class})
@Import({Seguranca.class, SegurancaDosAparelhos.class})
class AlertasControllerTest {
    private static final String CHAVE = "hd_chave-inventada-para-o-teste";
    private static final String CERTO = """
            {"valor": 31.4, "limite": 28, "medidoEm": "2027-10-18T14:10:00-03:00"}""";
    private static final Aparelho SENSOR = new Aparelho("Sensor do Lab 2", "Lab 2", Chaves.resumir(CHAVE));

    @Autowired
    private MockMvc api;
    @MockitoBean
    private Alertas alertas;
    @MockitoBean
    private Limite limite;
    @MockitoBean
    private Aparelhos aparelhos;
    @MockitoBean
    private Contas contas;

    @BeforeEach
    void oSensorTemCadastro() {
        when(aparelhos.findByChaveAndAtivoTrue(SENSOR.getChave())).thenReturn(Optional.of(SENSOR));
    }

    private ResultActions avisar(String chave, String corpo) throws Exception {
        return api.perform(post("/api/alertas").header("X-Api-Key", chave)
                .contentType(APPLICATION_JSON).content(corpo));
    }

    @Test
    void oPrimeiroAbreEORepetidoNao() throws Exception {
        when(alertas.receber(any(), eq(SENSOR)))
                .thenReturn(new AlertaResposta(41, true), new AlertaResposta(41, false));
        avisar(CHAVE, CERTO).andExpect(status().isCreated()).andExpect(jsonPath("$.chamado").value(41));
        avisar(CHAVE, CERTO).andExpect(status().isOk()).andExpect(jsonPath("$.novo").value(false));
    }

    @Test
    void semChaveOuComChaveErradaNaoPassa() throws Exception {
        api.perform(post("/api/alertas").contentType(APPLICATION_JSON).content(CERTO))
                .andExpect(status().isUnauthorized());
        avisar(CHAVE + "x", CERTO).andExpect(status().isUnauthorized());
        verifyNoInteractions(alertas);
    }

    @Test
    void aChaveDoAparelhoNaoAbreAPortaDasPessoas() throws Exception {
        api.perform(get("/api/eu").header("X-Api-Key", CHAVE)).andExpect(status().isUnauthorized());
    }

    @Test
    void aPortaDosAparelhosNaoCriaSessao() throws Exception {
        when(alertas.receber(any(), any())).thenReturn(new AlertaResposta(41, true));
        assertNull(avisar(CHAVE, CERTO).andReturn().getRequest().getSession(false));
    }

    @ParameterizedTest
    @ValueSource(strings = {
        "{\"limite\": 28, \"medidoEm\": \"2027-10-18T14:10:00-03:00\"}",
        "{\"valor\": 850, \"limite\": 28, \"medidoEm\": \"2027-10-18T14:10:00-03:00\"}",
        "{\"valor\": 31.4, \"limite\": 28, \"medidoEm\": \"18/10/2027 14:10\"}"})
    void dadoForaDoContratoEhRecusado(String corpo) throws Exception {
        avisar(CHAVE, corpo).andExpect(status().isBadRequest());
        verifyNoInteractions(alertas);
    }

    @Test
    void quemPassaDoCombinadoSabeQuantoEsperar() throws Exception {
        doThrow(new PedidosDemais()).when(limite).contar(any());
        avisar(CHAVE, CERTO).andExpect(status().isTooManyRequests()).andExpect(header().string("Retry-After", "60"));
    }

    @Test
    void doisJuntosNaoViramErroDoServidor() throws Exception {
        when(alertas.receber(any(), any())).thenThrow(new DataIntegrityViolationException("um_por_aparelho"));
        avisar(CHAVE, CERTO).andExpect(status().isConflict());
    }
}
