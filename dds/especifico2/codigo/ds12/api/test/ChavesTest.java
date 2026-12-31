package helpdesk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

class ChavesTest {
    @Test
    void cadaSorteioEhOutroELongo() {
        String chave = Chaves.sortear();
        assertTrue(chave.matches("hd_[A-Za-z0-9_-]{43}"), chave);
        assertNotEquals(chave, Chaves.sortear());
    }

    /** O resumo de "abc" está publicado na norma do SHA-256. */
    @Test
    void oResumoEhOMesmoEmQualquerLinguagem() {
        assertEquals("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", Chaves.resumir("abc"));
    }
}
