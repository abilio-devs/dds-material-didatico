package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertInstanceOf;

import java.time.LocalDate;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;

/** Cada política tem a própria tabela. Quem lê o teste lê a regra. */
class TriagemTest {
    private final Triagens triagens = new Triagens("2027-11-22", "2027-11-26");

    @ParameterizedTest
    @CsvSource({"true, false, alta", "true, true, alta", "false, true, média", "false, false, baixa"})
    void nosDiasNormais(boolean salaInteira, boolean impede, String esperada) {
        assertEquals(esperada, new TriagemNormal().classificar(salaInteira, impede));
    }

    @ParameterizedTest
    @CsvSource({"true, false, alta", "false, true, alta", "false, false, baixa"})
    void emSemanaDeProvas(boolean salaInteira, boolean impede, String esperada) {
        assertEquals(esperada, new TriagemDeProvas().classificar(salaInteira, impede));
    }

    @ParameterizedTest
    @ValueSource(strings = {"2027-11-22", "2027-11-26"})
    void oPrimeiroEOUltimoDiaContam(String dia) {
        assertInstanceOf(TriagemDeProvas.class, triagens.para(LocalDate.parse(dia)));
    }
}
