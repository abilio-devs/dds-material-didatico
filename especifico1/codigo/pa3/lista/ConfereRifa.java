/** Confere o exercício 17. Crie a classe Rifa. */
public class ConfereRifa {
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
        Rifa rifa = new Rifa(50);
        conferir("todos livres", 50, rifa.livres());
        rifa.vender(7, "Caio");
        conferir("o dono do 7", "Caio", rifa.dono(7));
        recusa("vender o 7 de novo", () -> rifa.vender(7, "Bia"));
        conferir("o 7 continua do Caio", "Caio", rifa.dono(7));
        recusa("número 0", () -> rifa.vender(0, "Bia"));
        recusa("número 51", () -> rifa.vender(51, "Bia"));
        rifa.vender(50, "Bia");
        conferir("sobraram 48", 48, rifa.livres());
        conferir("número sem dono", "livre", rifa.dono(8));
        System.out.println(certos + " de " + total + " certos");
    }
}
