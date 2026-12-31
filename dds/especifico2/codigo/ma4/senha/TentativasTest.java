package helpdesk;

import static java.time.Duration.ZERO;
import static java.time.Duration.ofMinutes;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

/** O combinado: quatro erros de graça. No quinto, a conta espera. */
class TentativasTest {
    private final Clock relogio = mock(Clock.class);
    private final Tentativas tentativas = new Tentativas(relogio);
    private Instant agora = Instant.parse("2027-11-16T10:00:00Z");

    @BeforeEach
    void oRelogioAnda() {
        when(relogio.instant()).thenAnswer(pergunta -> agora);
    }

    private void errar(String usuario, int vezes) {
        for (int i = 0; i < vezes; i++) {
            tentativas.errou(usuario);
        }
    }

    @Test
    void quatroErrosNaoFazemEsperar() {
        errar("ana", 4);
        assertEquals(ZERO, tentativas.falta("ana"));
    }

    @Test
    void oQuintoErroEsperaUmMinuto() {
        errar("ana", 5);
        assertEquals(ofMinutes(1), tentativas.falta("ana"));
        agora = agora.plus(Duration.ofSeconds(60));
        assertEquals(ZERO, tentativas.falta("ana"));
    }

    @Test
    void cadaErroDepoisDobraAEsperaAteQuinze() {
        errar("ana", 5);
        for (int minutos : new int[] {2, 4, 8, 15, 15, 15}) {
            tentativas.errou("ana");
            assertEquals(ofMinutes(minutos), tentativas.falta("ana"));
        }
    }

    @Test
    void quemAcertaComecaDoZero() {
        errar("ana", 4);
        tentativas.acertou("ana");
        errar("ana", 4);
        assertEquals(ZERO, tentativas.falta("ana"));
    }

    @Test
    void oErroDeUmaContaNaoTravaAOutra() {
        errar("ana", 5);
        assertEquals(ZERO, tentativas.falta("carla"));
    }

    @Test
    void maiusculaEEspacoNaoEnganamAContagem() {
        errar("ana", 3);
        errar(" ANA ", 2);
        assertEquals(ofMinutes(1), tentativas.falta("ana"));
    }
}
