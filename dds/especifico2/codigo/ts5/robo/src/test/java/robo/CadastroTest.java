package robo;

import org.junit.jupiter.api.Test;

class CadastroTest {
    @Test
    void devolveOQueRecebeuENasceAberto() {
        // TODO: no Passo 3, este teste passa a olhar mais do que o código
        Api.abrir("Lab 2", "A caixa d'água <pingou>", "n", "n")
                .statusCode(201);
    }
}
