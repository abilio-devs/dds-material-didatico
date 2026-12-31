package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.time.LocalDateTime;
import org.junit.jupiter.api.Test;

/** As mudanças que um chamado aceita. Java puro: não liga nada. */
class ChamadoTest {
    private static final Conta CARLA = new Conta("carla", "Carla", "{bcrypt}x", Papel.TECNICO);
    private static final Conta DANI = new Conta("dani", "Dani", "{bcrypt}x", Papel.TECNICO);

    private final Chamado chamado = new Chamado("Lab 2", "Sem internet", "alta",
            LocalDateTime.parse("2027-09-28T09:00:00"), null, null);

    @Test
    void deAbertoAResolvido() {
        chamado.assumir(CARLA);
        assertEquals(Situacao.EM_ATENDIMENTO, chamado.getSituacao());
        assertEquals("Carla", chamado.getAtendidoPor().getNome());
        chamado.resolver();
        assertEquals(Situacao.RESOLVIDO, chamado.getSituacao());
    }

    @Test
    void ninguemAssumeOQueJaTemDono() {
        chamado.assumir(CARLA);
        assertThrows(MudancaInvalida.class, () -> chamado.assumir(DANI));
        assertEquals("Carla", chamado.getAtendidoPor().getNome());
    }

    // Falta um teste, e é seu: não se resolve o que ninguém assumiu.
}
