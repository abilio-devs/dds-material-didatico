import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

/** O ambiente aqui é um mapa: assim o teste não depende da máquina em que roda. */
class ConfiguracaoTest {
    private static final Map<String, String> COMPLETA = Map.of(
            "PORT", "10000", "ENDERECO", "0.0.0.0", "REGISTRO", "tela",
            "BANCO_URL", "jdbc:postgresql://exemplo/banco", "BANCO_USUARIO", "dona", "BANCO_SENHA", "inventada-1",
            "ACESSO_USUARIO", "piloto", "ACESSO_SENHA", "inventada-2");

    @Test
    void semNadaEComoAntes() {
        Configuracao c = new Configuracao(Map.of());
        assertEquals(8080, c.porta());
        assertEquals("127.0.0.1", c.endereco());
        assertFalse(c.abertoParaARede());
        assertFalse(c.temBanco());
        assertEquals(List.of(), c.problemas());
    }

    @Test
    void obedeceAoAmbiente() {
        Configuracao c = new Configuracao(COMPLETA);
        assertEquals(10000, c.porta());
        assertTrue(c.abertoParaARede());
        assertTrue(c.registroNaTela());
        assertEquals("dona", c.banco().getProperty("user"));
        assertEquals("inventada-1", c.banco().getProperty("password"));
        assertEquals(List.of(), c.problemas());
    }

    @Test
    void espacoNaPontaNaoAtrapalha() {
        assertEquals(9000, new Configuracao(Map.of("PORT", " 9000 ")).porta());
    }

    @Test
    void vazioEComoNaoTer() {
        assertEquals("127.0.0.1", new Configuracao(Map.of("ENDERECO", "  ")).endereco());
    }

    @Test
    void portaQueNaoENumeroDizOQueVeio() {
        IllegalStateException erro = assertThrows(IllegalStateException.class,
                () -> new Configuracao(Map.of("PORT", "oitenta")).porta());
        assertTrue(erro.getMessage().contains("oitenta"));
    }

    @Test
    void abertoParaARedeExigeBancoEPorteiro() {
        List<String> faltam = new Configuracao(Map.of("ENDERECO", "0.0.0.0")).problemas();
        assertEquals(3, faltam.size());
        assertTrue(faltam.get(0).startsWith("falta BANCO_URL"));
        assertTrue(faltam.get(1).startsWith("falta ACESSO_USUARIO"));
        assertTrue(faltam.get(2).startsWith("falta ACESSO_SENHA"));
    }

    @Test
    void bancoPelaMetadeNaoLiga() {
        List<String> faltam = new Configuracao(Map.of("BANCO_URL", "jdbc:x", "BANCO_USUARIO", "dona")).problemas();
        assertEquals(1, faltam.size());
        assertTrue(faltam.get(0).startsWith("falta BANCO_SENHA"));
    }

    @Test
    void oAvisoNuncaMostraUmValor() {
        String faltam = new Configuracao(Map.of("ENDERECO", "0.0.0.0", "ACESSO_SENHA", "nao-me-mostre",
                "BANCO_URL", "jdbc:segredo")).problemas().toString();
        assertFalse(faltam.contains("nao-me-mostre"));
        assertFalse(faltam.contains("jdbc:segredo"));
    }
}
