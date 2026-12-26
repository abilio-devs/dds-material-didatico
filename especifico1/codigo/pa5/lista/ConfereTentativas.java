import java.io.IOException;

/** Confere o exercício 16. Crie a interface Acao e a classe Tentativas. */
public class ConfereTentativas {
    static int certos = 0;
    static int total = 0;

    static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo   " + caso);
        } else {
            System.out.println("ERRADO  " + caso + ": esperava <" + esperado + ">, veio <" + veio + ">");
        }
    }

    /** Certo se a ação for recusada com uma exceção. */
    static void recusa(String caso, Runnable acao) {
        total++;
        try {
            acao.run();
            System.out.println("ERRADO  " + caso + ": devia ser recusado");
        } catch (IllegalArgumentException | IllegalStateException erro) {
            certos++;
            System.out.println("certo   " + caso);
        }
    }

    public static void main(String[] args) throws IOException {
        int[] chamadas = {0};
        conferir("deu certo na terceira", 3, Tentativas.repetir(5, () -> {
            chamadas[0]++;
            if (chamadas[0] < 3) {
                throw new IOException("rede caiu");
            }
        }));
        chamadas[0] = 0;
        try {
            Tentativas.repetir(4, () -> {
                chamadas[0]++;
                throw new IOException("rede caiu " + chamadas[0]);
            });
            conferir("devia desistir", "exceção", "nada");
        } catch (IOException erro) {
            conferir("desiste com o último erro", "rede caiu 4", erro.getMessage());
        }
        conferir("tentou quatro vezes", 4, chamadas[0]);
        chamadas[0] = 0;
        try {
            Tentativas.repetir(4, () -> {
                chamadas[0]++;
                throw new IllegalArgumentException("endereço errado");
            });
        } catch (IllegalArgumentException erro) {
            conferir("erro de quem chamou não se repete", 1, chamadas[0]);
        }
        System.out.println(certos + " de " + total + " certos");
    }
}
