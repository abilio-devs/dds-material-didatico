package robo;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

/** Cinco testes verdes que não provam o que o nome promete. Copie para src/test/java/robo. */
class MentirososTest {
    @Test
    void naoAchaOQueNaoExiste() {
        assertNotNull(Api.ver(999_999).extract().path("erro"));
    }

    @Test
    void naoResolveOQueNinguemAssumiu() {
        int numero = Api.novoEm("ABERTO");
        Api.agir(numero, "resolver").statusCode(409);
    }

    @Test
    void problemaCurtoApontaOCampo() {
        int codigo = Api.abrir("105", "Oi", "n", "n").extract().statusCode();
        assertTrue(codigo >= 400);
    }

    @Test
    void chamadoNovoNaoEstaAtrasado() {
        String atrasado = Api.abrir("105", "O mouse sumiu", "n", "n").extract().jsonPath().getString("atrasado");
        assertFalse(Boolean.parseBoolean(atrasado));
    }

    @Test
    void guardaOProblemaInteiro() {
        try {
            int numero = Api.abrir("105", "x".repeat(300), "n", "n").extract().path("numero");
            String problema = Api.ver(numero).extract().path("problema");
            assertTrue(problema.length() == 300);
        } catch (AssertionError erro) {
            System.out.println("às vezes falha, deve ser a rede");
        }
    }
}
