/** Confere o exercício 16. Crie a classe Drone. */
public class ConfereDrone {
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
        Drone drone = new Drone();
        conferir("sai da caixa com 100", 100, drone.getBateria());
        drone.voar(20);
        conferir("20 minutos gastam 60", 40, drone.getBateria());
        recusa("14 minutos precisam de 42", () -> drone.voar(14));
        conferir("não decolou, não gastou", 40, drone.getBateria());
        recusa("minutos negativos", () -> drone.voar(-5));
        drone.carregar(50);
        conferir("carregou 50", 90, drone.getBateria());
        drone.carregar(50);
        conferir("não passa de 100", 100, drone.getBateria());
        System.out.println(certos + " de " + total + " certos");
    }
}
