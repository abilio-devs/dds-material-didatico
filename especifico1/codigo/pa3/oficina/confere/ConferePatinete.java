/** Confere a Oficina. Rode: bash rodar.sh ConferePatinete */
public class ConferePatinete {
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
        Patinete p = new Patinete("P-07", 40);
        conferir("código", "P-07", p.getCodigo());
        conferir("nasce livre", Estado.LIVRE, p.getEstado());
        recusa("bateria de 120", () -> new Patinete("P-08", 120));
        recusa("devolver sem ter saído", () -> p.devolver(10));
        p.liberar();
        conferir("saiu", Estado.EM_USO, p.getEstado());
        recusa("liberar de novo", () -> p.liberar());
        conferir("10 minutos custam 500 centavos", 500, p.devolver(10));
        conferir("gastou 20 de bateria", 20, p.getBateria());
        conferir("com 20, ainda está livre", Estado.LIVRE, p.getEstado());
        p.liberar();
        p.devolver(1);
        conferir("com 18, vai carregar", Estado.CARREGANDO, p.getEstado());
        recusa("liberar carregando", () -> p.liberar());
        p.carregar();
        conferir("carregado e livre", "LIVRE com 100", p.getEstado() + " com " + p.getBateria());
        System.out.println(certos + " de " + total + " certos");
    }
}
