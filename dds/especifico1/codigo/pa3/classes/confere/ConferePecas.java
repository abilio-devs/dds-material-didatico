/** Confere o Passo 4. Rode: bash rodar.sh ConferePecas */
public class ConferePecas {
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
        Tecnico carla = new Tecnico("T03", "Carla");
        conferir("matrícula", "T03", carla.getMatricula());
        conferir("nome", "Carla", carla.getNome());
        recusa("técnico sem nome", () -> new Tecnico("T04", " "));
        recusa("técnico sem matrícula", () -> new Tecnico("", "Rui"));
        Equipamento projetor = new Equipamento("PC-0340", "projetor");
        conferir("patrimônio", "PC-0340", projetor.getPatrimonio());
        conferir("tipo", "projetor", projetor.getTipo());
        recusa("equipamento sem patrimônio", () -> new Equipamento("", "mouse"));
        System.out.println(certos + " de " + total + " certos");
    }
}
