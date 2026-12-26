import java.time.LocalDateTime;

/** Confere os Passos 1 a 3. Rode: bash rodar.sh ConfereTipos */
public class ConfereTipos {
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
        Chamado comum = new Chamado(1, "105", "Mouse falhando", "média", oito);
        comum.anotar("Denise", "É o da mesa 4");
        conferir("autor do comentário", "Denise", comum.getHistorico().get(0).getAutor());
        conferir("comum, média: 24 h", 24, comum.prazoEmHoras());
        conferir("conta, média: 4 h", 4, new ChamadoDeConta(2, "105", "Senha", "média", oito).prazoEmHoras());
        conferir("conta, alta: continua 2 h", 2, new ChamadoDeConta(3, "105", "Senha", "alta", oito).prazoEmHoras());
        Chamado conta = new ChamadoDeConta(4, "105", "Senha", "baixa", oito);
        conferir("conta vence ao meio-dia", oito.plusHours(4), conta.vencimento());
        ChamadoDeEquipamento projetor = new ChamadoDeEquipamento(5, "105", "Sem imagem", "média", oito,
                new Equipamento("PC-0340", "projetor"));
        conferir("equipamento, média: 24 h", 24, projetor.prazoEmHoras());
        projetor.pedirPeca("lâmpada");
        conferir("com a peça: 96 h", 96, projetor.prazoEmHoras());
        recusa("equipamento sem dizer qual", () -> new ChamadoDeEquipamento(6, "105", "Tela", "alta", oito, null));
        ChamadoDeInstalacao editor = new ChamadoDeInstalacao(7, "Lab 2", "Editor", oito, oito.plusHours(100));
        conferir("instalação: um dia antes da aula", 76, editor.prazoEmHoras());
        recusa("aula daqui a 23 horas", () -> new ChamadoDeInstalacao(8, "Lab 2", "Editor", oito, oito.plusHours(23)));
        recusa("assumir sem autorização", () -> editor.assumir(carla));
        editor.autorizar();
        editor.assumir(carla);
        conferir("autorizado, foi assumido", Situacao.EM_ATENDIMENTO, editor.getSituacao());
        System.out.println(certos + " de " + total + " certos");
    }
}
