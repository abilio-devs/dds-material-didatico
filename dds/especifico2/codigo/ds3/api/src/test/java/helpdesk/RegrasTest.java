package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;

class RegrasTest {
    @Test
    void aSalaInteiraEAlta() {
        assertEquals("alta", Regras.classificar(true, false));
    }

    @Test
    void impedirUmaPessoaEMedia() {
        assertEquals("média", Regras.classificar(false, true));
    }

    @Test
    void oRestoEBaixa() {
        assertEquals("baixa", Regras.classificar(false, false));
    }

    @Test
    void prioridadeInventadaERecusada() {
        assertThrows(IllegalArgumentException.class, () -> Regras.prazo("urgentíssima"));
    }
}
