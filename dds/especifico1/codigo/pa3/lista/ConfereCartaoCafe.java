/** Confere o exercício 6. Crie a classe CartaoCafe. */
public class ConfereCartaoCafe {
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
        CartaoCafe cartao = new CartaoCafe("Rosa");
        conferir("nome", "Rosa", cartao.getNome());
        conferir("começa sem selo", 0, cartao.getSelos());
        recusa("trocar sem selos", () -> cartao.trocar());
        for (int i = 0; i < 9; i++) {
            cartao.carimbar();
        }
        recusa("trocar com 9", () -> cartao.trocar());
        cartao.carimbar();
        cartao.carimbar();
        cartao.trocar();
        conferir("11 selos, trocou, sobrou 1", 1, cartao.getSelos());
        System.out.println(certos + " de " + total + " certos");
    }
}
