/** Confere a caça aos defeitos do Passo 7. */
public class ConfereKaraoke {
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

    public static void main(String[] args) {
        Karaoke k = new Karaoke();
        conferir("fila vazia", "ninguém", k.chamar());
        for (int i = 1; i <= 5; i++) {
            conferir("entra o " + i, true, k.entrar("Pessoa " + i));
        }
        conferir("o sexto não entra", false, k.entrar("Pessoa 6"));
        conferir("canta o primeiro", "Pessoa 1", k.chamar());
        conferir("sem notas, média 0", 0.0, k.media());
        k.darNota("8");
        k.darNota("9");
        conferir("média com decimais", 8.5, k.media());
        recusa("nota que não é número", () -> k.darNota("dez"));
        recusa("nota 11", () -> k.darNota("11"));
        conferir("as recusadas não contam", 2, k.quantasNotas());
        System.out.println(certos + " de " + total + " certos");
    }
}
