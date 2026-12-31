package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.math.BigDecimal;
import java.time.Clock;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.time.ZoneId;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.mockito.ArgumentCaptor;

/** Testa o que acontece quando um aparelho avisa. Agora são 14:12 em São Paulo. */
class AlertasTest {
    private final Aparelho sensor = new Aparelho("Sensor do Lab 2", "Lab 2", "x");
    private final Chamados chamados = mock(Chamados.class);
    private final List<Object> fatos = new ArrayList<>();
    private final Alertas alertas = new Alertas(chamados, new Triagens("2027-11-22", "2027-11-26"), fatos::add,
            Clock.fixed(Instant.parse("2027-10-18T17:12:00Z"), ZoneId.of("America/Sao_Paulo")));

    @BeforeEach
    void oBancoDevolveOQueRecebe() {
        when(chamados.save(any(Chamado.class))).thenAnswer(pedido -> pedido.getArgument(0));
    }

    private static Alerta medidoEm(String quando) {
        return new Alerta(new BigDecimal("31.4"), new BigDecimal("28"), OffsetDateTime.parse(quando));
    }

    private Chamado aberto() {
        ArgumentCaptor<Chamado> guardado = ArgumentCaptor.forClass(Chamado.class);
        verify(chamados).save(guardado.capture());
        return guardado.getValue();
    }

    @Test
    void oPrimeiroAvisoAbreNaSalaDoCadastro() {
        assertTrue(alertas.receber(medidoEm("2027-10-18T14:10:00-03:00"), sensor).novo());
        Chamado chamado = aberto();
        assertEquals("Lab 2", chamado.getSala());
        assertEquals("alta", chamado.getPrioridade());
        assertEquals("Calor: 31,4 °C às 14:10. O limite é 28,0 °C.", chamado.getProblema());
        assertNull(chamado.getAbertoPor());
        assertEquals(1, fatos.size());
    }

    @Test
    void aHoraDeOutroFusoViraANossa() {
        alertas.receber(medidoEm("2027-10-18T17:10:00Z"), sensor);
        assertTrue(aberto().getProblema().contains("14:10"));
    }

    @Test
    void repetirDevolveOQueJaEstaAndando() {
        Chamado andando = new Chamado("Lab 2", "Calor", "alta", null, null, null);
        when(chamados.findFirstByAparelhoAndSituacaoIn(eq(sensor), any())).thenReturn(Optional.of(andando));
        assertFalse(alertas.receber(medidoEm("2027-10-18T14:11:00-03:00"), sensor).novo());
        verify(chamados, never()).save(any());
        assertEquals(List.of(), fatos);
    }

    @ParameterizedTest
    @ValueSource(strings = {"1970-01-01T00:00:12Z", "2027-10-18T14:30:00-03:00"})
    void relogioErradoNaoAbreChamado(String quando) {
        assertThrows(AlertaInvalido.class, () -> alertas.receber(medidoEm(quando), sensor));
        verify(chamados, never()).save(any());
    }
}
