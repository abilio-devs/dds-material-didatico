import java.time.LocalDateTime;

/** Confere o Passo 5. Rode: bash rodar.sh ConfereVida */
public class ConfereVida {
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
        Tecnico carla = new Tecnico("T03", "Carla");
        Chamado c = new Chamado(41, "Lab 2", "Sem internet", "alta", oito);
        conferir("nasce aberto", Situacao.ABERTO, c.getSituacao());
        recusa("resolver antes de assumir", () -> c.resolver(carla, oito));
        c.assumir(carla);
        conferir("em atendimento", Situacao.EM_ATENDIMENTO, c.getSituacao());
        conferir("com a Carla", "Carla", c.getTecnico().getNome());
        recusa("assumir de novo", () -> c.assumir(carla));
        c.resolver(carla, oito.plusHours(1));
        conferir("resolvido", Situacao.RESOLVIDO, c.getSituacao());
        conferir("resolvido não atrasa mais", false, c.atrasado(oito.plusHours(50)));
        c.recusar("A internet caiu de novo");
        conferir("recusado volta para a Carla", Situacao.EM_ATENDIMENTO, c.getSituacao());
        conferir("o motivo ficou", 1, c.getHistorico().size());
        c.resolver(carla, oito);
        conferir("71 horas: não fecha", false, c.fecharSemResposta(oito.plusHours(71)));
        conferir("72 horas: fecha", true, c.fecharSemResposta(oito.plusHours(72)));
        LocalDateTime fechou = oito.plusHours(72);
        recusa("121 horas: não reabre", () -> c.reabrir("Caiu", fechou.plusHours(121)));
        c.reabrir("Caiu", fechou.plusHours(120));
        conferir("120 horas: reabre", Situacao.ABERTO, c.getSituacao());
        conferir("reaberto fica sem técnico", true, c.getTecnico() == null);
        System.out.println(certos + " de " + total + " certos");
    }
}
