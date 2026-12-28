import java.util.List;

/** Confere o exercício 17. Crie Exigencia, TamanhoMinimo, TemNumero e Porteiro. */
public class ConfereSenha {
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
        Porteiro porteiro = new Porteiro();
        conferir("sem exigências, tudo passa", List.of(), porteiro.problemas("a"));
        porteiro.exigir(new TamanhoMinimo(8));
        porteiro.exigir(new TemNumero());
        conferir("falham as duas", List.of("use pelo menos 8 caracteres", "use pelo menos um número"), porteiro.problemas("gato"));
        conferir("falta o número", List.of("use pelo menos um número"), porteiro.problemas("gatoazul"));
        conferir("falta tamanho", List.of("use pelo menos 8 caracteres"), porteiro.problemas("gato7"));
        conferir("passa", List.of(), porteiro.problemas("gatoazul7"));
        System.out.println(certos + " de " + total + " certos");
    }
}
