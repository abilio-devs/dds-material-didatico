/** Confere o exercício 6. Crie ContaDeLuz e ContaSocial. */
public class ConfereLuz {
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
        conferir("comum, 100 kWh", 9000, new ContaDeLuz(100).valor());
        conferir("social, 40 kWh", 1800, new ContaSocial(40).valor());
        conferir("social, 50 kWh", 2250, new ContaSocial(50).valor());
        conferir("social, 60 kWh", 3150, new ContaSocial(60).valor());
        ContaDeLuz conta = new ContaSocial(100);
        conferir("a social é uma conta de luz", 6750, conta.valor());
        recusa("consumo negativo", () -> new ContaSocial(-1));
        System.out.println(certos + " de " + total + " certos");
    }
}
