/** Confere o exercício 16. Crie Monstro, Tartaruga e Fantasma. */
public class ConfereMonstros {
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
        Monstro comum = new Monstro(50);
        comum.levarDano(20);
        conferir("comum perde 20", 30, comum.getVida());
        comum.levarDano(99);
        conferir("a vida não fica negativa", 0, comum.getVida());
        Monstro tartaruga = new Tartaruga(50);
        tartaruga.levarDano(20);
        conferir("a tartaruga perde metade", 40, tartaruga.getVida());
        Monstro fantasma = new Fantasma(50);
        fantasma.levarDano(20);
        conferir("o primeiro golpe atravessa o fantasma", 50, fantasma.getVida());
        fantasma.levarDano(20);
        conferir("o segundo acerta", 30, fantasma.getVida());
        fantasma.levarDano(20);
        conferir("o terceiro também", 10, fantasma.getVida());
        System.out.println(certos + " de " + total + " certos");
    }
}
