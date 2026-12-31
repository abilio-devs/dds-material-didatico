package helpdesk;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.time.Clock;
import java.time.Instant;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

/** O combinado é dez por minuto, para cada aparelho. */
class LimiteTest {
    private final Clock relogio = mock(Clock.class);
    private final Limite limite = new Limite(relogio);

    @BeforeEach
    void oSensor1UsouTudo() {
        agora("2027-10-18T17:12:05Z");
        for (int i = 0; i < Limite.POR_MINUTO; i++) {
            limite.contar(1);
        }
    }

    private void agora(String quando) {
        when(relogio.instant()).thenReturn(Instant.parse(quando));
    }

    @Test
    void oDecimoPrimeiroEspera() {
        assertThrows(PedidosDemais.class, () -> limite.contar(1));
    }

    @Test
    void umAparelhoNaoGastaACotaDoOutro() {
        assertDoesNotThrow(() -> limite.contar(2));
    }

    @Test
    void noMinutoSeguinteComecaDeNovo() {
        agora("2027-10-18T17:13:00Z");
        assertDoesNotThrow(() -> limite.contar(1));
    }
}
