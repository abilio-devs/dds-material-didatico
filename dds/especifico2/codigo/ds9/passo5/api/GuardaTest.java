package helpdesk;

import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

import java.time.Clock;
import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;
import org.junit.jupiter.api.Test;

/** O prazo é uma promessa. O teste guarda o número prometido. */
class GuardaTest {
    @Test
    void esqueceOsNomesDepoisDeDozeMeses() {
        Chamados chamados = mock(Chamados.class);
        Clock relogio = Clock.fixed(Instant.parse("2027-10-26T06:00:00Z"), ZoneId.of("America/Sao_Paulo"));
        new Guarda(chamados, relogio).esquecer();
        verify(chamados).esquecerPessoas(LocalDateTime.parse("2026-10-26T03:00:00"));
    }
}
