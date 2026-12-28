import java.time.LocalDateTime;

/** Confere os Passos 2 e 3. Rode: bash rodar.sh ConfereAbertura */
public class ConfereAbertura {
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
        LocalDateTime oito = LocalDateTime.of(2027, 3, 8, 8, 0);
        Chamado c = new Chamado(41, "Lab 2", "Sem internet", "alta", oito);
        conferir("número", 41, c.getNumero());
        conferir("sala", "Lab 2", c.getSala());
        conferir("problema", "Sem internet", c.getProblema());
        conferir("prioridade", "alta", c.getPrioridade());
        recusa("prioridade inventada", () -> new Chamado(42, "105", "Som", "urgentíssima", oito));
        conferir("vence às 10h", LocalDateTime.of(2027, 3, 8, 10, 0), c.vencimento());
        conferir("às 10h em ponto não atrasou", false, c.atrasado(oito.plusHours(2)));
        conferir("às 10h01 atrasou", true, c.atrasado(oito.plusHours(2).plusMinutes(1)));
        System.out.println(certos + " de " + total + " certos");
    }
}
