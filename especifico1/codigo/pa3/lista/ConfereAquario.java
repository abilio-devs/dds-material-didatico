/** Confere o exercício 7. Crie a classe Aquario. */
public class ConfereAquario {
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
        Aquario aquario = new Aquario(25);
        conferir("começa em 25", 25, aquario.getTemperatura());
        aquario.mudar(5);
        conferir("sobe até 30", 30, aquario.getTemperatura());
        recusa("31 é demais", () -> aquario.mudar(1));
        conferir("a recusa não mudou nada", 30, aquario.getTemperatura());
        aquario.mudar(-12);
        conferir("desce até 18", 18, aquario.getTemperatura());
        recusa("17 é de menos", () -> aquario.mudar(-1));
        recusa("não nasce fora da faixa", () -> new Aquario(40));
        System.out.println(certos + " de " + total + " certos");
    }
}
