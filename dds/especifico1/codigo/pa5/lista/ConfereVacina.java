/** Confere o exercício 6. Crie Termometro e MedidaInvalida. */
public class ConfereVacina {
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
        try {
            conferir("com vírgula", 4.5, Termometro.ler("4,5"));
            conferir("com ponto e espaços", 2.0, Termometro.ler(" 2.0 "));
            conferir("negativo", -3.0, Termometro.ler("-3"));
        } catch (MedidaInvalida erro) {
            conferir("não devia recusar", "nada", erro.getMessage());
        }
        for (String ruim : new String[] {"frio", "", "900"}) {
            try {
                Termometro.ler(ruim);
                conferir("devia recusar <" + ruim + ">", "MedidaInvalida", "nada");
            } catch (MedidaInvalida erro) {
                conferir("recusa <" + ruim + "> e diz o que veio", true, erro.getMessage().contains("<" + ruim + ">"));
            }
        }
        System.out.println(certos + " de " + total + " certos");
    }
}
