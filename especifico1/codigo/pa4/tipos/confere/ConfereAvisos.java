import java.time.LocalDateTime;
import java.util.ArrayList;

/** Confere os Passos 4 e 6. Rode: bash rodar.sh ConfereAvisos */
public class ConfereAvisos {
    /** Um avisador só para o teste: anota tudo em vez de mostrar. */
    static class AvisoAnotado implements Avisador {
        final ArrayList<String> linhas = new ArrayList<>();

        @Override
        public void avisar(Chamado chamado, String mensagem) {
            linhas.add("#" + chamado.getNumero() + " " + mensagem);
        }
    }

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
        AvisoAnotado caderno = new AvisoAnotado();
        HelpDesk desk = new HelpDesk(caderno);
        desk.guardar(new ChamadoDeConta(desk.novoNumero(), "105", "Senha", "baixa", oito));
        conferir("avisou a chegada", "#1 recebido, prazo de 4 h", caderno.linhas.get(0));
        Chamado comum = desk.abrir("Lab 2", "Mouse falhando", "baixa", oito);
        conferir("o abrir usa o próximo número", 2, comum.getNumero());
        conferir("o abrir também avisa", 2, caderno.linhas.size());
        recusa("número repetido", () -> desk.guardar(new Chamado(1, "105", "Som", "alta", oito)));
        conferir("às 12h, ninguém atrasou", 0, desk.avisarAtrasados(oito.plusHours(4)));
        conferir("às 13h, só a conta atrasou", 1, desk.avisarAtrasados(oito.plusHours(5)));
        conferir("avisou o atraso", "#1 passou do prazo", caderno.linhas.get(2));
        conferir("sem avisador, continua funcionando", 1, new HelpDesk().abrir("105", "Som", "alta", oito).getNumero());
        System.out.println(certos + " de " + total + " certos");
    }
}
