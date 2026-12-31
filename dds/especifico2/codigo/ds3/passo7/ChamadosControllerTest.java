package helpdesk;

import static org.hamcrest.Matchers.hasSize;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.time.Clock;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.util.List;
import java.util.Optional;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.data.domain.Sort;
import org.springframework.http.MediaType;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

/** Testa os endereços sem ligar o servidor e sem banco: os chamados são de mentira. */
@WebMvcTest(ChamadosController.class)
class ChamadosControllerTest {
    private static final ZoneId BRASILIA = ZoneId.of("America/Sao_Paulo");

    @Autowired
    private MockMvc api;
    @MockitoBean
    private Chamados chamados;
    @MockitoBean
    private Clock relogio;

    @BeforeEach
    void oRelogioPara() {
        when(relogio.instant()).thenReturn(Instant.parse("2027-08-17T13:00:00Z"));
        when(relogio.getZone()).thenReturn(BRASILIA);
    }

    private static Chamado chamado(String prioridade, String abertoEm) {
        return new Chamado("Lab 2", "Sem internet", prioridade, LocalDateTime.parse(abertoEm));
    }

    @Test
    void listaComOPrazoCalculado() throws Exception {
        when(chamados.findAll(any(Sort.class))).thenReturn(List.of(
                chamado("alta", "2027-08-17T07:00:00"), chamado("alta", "2027-08-17T09:00:00")));
        api.perform(get("/api/chamados"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$", hasSize(2)))
                .andExpect(jsonPath("$[0].venceEm").value("2027-08-17T09:00:00"))
                .andExpect(jsonPath("$[0].atrasado").value(true))
                .andExpect(jsonPath("$[1].atrasado").value(false));
    }

    @Test
    void mostraUm() throws Exception {
        when(chamados.findById(41)).thenReturn(Optional.of(chamado("baixa", "2027-08-17T09:00:00")));
        api.perform(get("/api/chamados/41"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.sala").value("Lab 2"));
    }

    @Test
    void abreEClassifica() throws Exception {
        when(chamados.save(any(Chamado.class))).thenAnswer(pedido -> pedido.getArgument(0));
        api.perform(post("/api/chamados").contentType(MediaType.APPLICATION_JSON).content("""
                        {"sala": "105", "problema": "O projetor não liga", "salaInteira": false, "impede": true}
                        """))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.prioridade").value("média"))
                .andExpect(jsonPath("$.situacao").value("ABERTO"))
                .andExpect(jsonPath("$.abertoEm").value("2027-08-17T10:00:00"));
    }

    @Test
    void semSalaDevolve400ENaoGrava() throws Exception {
        api.perform(post("/api/chamados").contentType(MediaType.APPLICATION_JSON).content("""
                        {"problema": "O projetor não liga", "salaInteira": false, "impede": true}
                        """))
                .andExpect(status().isBadRequest());
        verify(chamados, never()).save(any());
    }

    // Faltam dois testes, e eles são seus: o número que não existe e a prioridade inventada.
}
