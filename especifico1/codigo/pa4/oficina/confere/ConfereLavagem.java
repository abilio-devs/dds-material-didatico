/** Confere a Oficina. Rode: bash rodar.sh ConfereLavagem */
public class ConfereLavagem {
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
        Lavagem simples = new Lavagem("ABC1D23");
        conferir("simples: 30 min", 30, simples.minutos());
        conferir("simples: 4000 centavos", 4000, simples.preco());
        recusa("sem placa", () -> new Lavagem(" "));
        Lavagem moto = new LavagemDeMoto("MOT0A11");
        conferir("moto: 20 min", 20, moto.minutos());
        conferir("moto: 2500 centavos", 2500, moto.preco());
        LavagemCompleta completa = new LavagemCompleta("XYZ9K88");
        conferir("completa: o dobro do preço", 8000, completa.preco());
        conferir("completa: 60 min a mais", 90, completa.minutos());
        completa.encontrarBarro();
        conferir("com barro: mais 2000", 10000, completa.preco());
        conferir("com barro: mais 15 min", 105, completa.minutos());
        Patio patio = new Patio();
        patio.receber(simples);
        patio.receber(completa);
        patio.receber(moto);
        conferir("a moto espera os dois da frente", 135, patio.esperaDe("MOT0A11"));
        conferir("o primeiro não espera", 0, patio.esperaDe("ABC1D23"));
        conferir("caixa do dia", 16500, patio.caixa());
        System.out.println(certos + " de " + total + " certos");
    }
}
