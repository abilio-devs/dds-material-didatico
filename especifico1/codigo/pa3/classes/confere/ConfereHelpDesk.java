import java.time.LocalDateTime;
import java.util.Map;

/** Confere o Passo 6. Rode: bash rodar.sh ConfereHelpDesk */
public class ConfereHelpDesk {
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
        HelpDesk desk = new HelpDesk();
        Chamado um = desk.abrir("Lab 2", "Mouse falhando", "baixa", oito);
        Chamado dois = desk.abrir("Lab 2", "Sem internet", "alta", oito);
        conferir("primeiro número", 1, um.getNumero());
        conferir("segundo número", 2, dois.getNumero());
        conferir("busca o 2", true, desk.buscar(2) == dois);
        conferir("busca o 9", true, desk.buscar(9) == null);
        conferir("por sala", Map.of("Lab 2", 2), desk.contarPorSala());
        conferir("um atrasado às 11h", 1, desk.contarAtrasados(oito.plusHours(3)));
        Tecnico carla = new Tecnico("T03", "Carla");
        dois.assumir(carla);
        dois.resolver(carla, oito.plusHours(1));
        conferir("resolvido sai dos abertos", 1, desk.contarAbertos());
        try {
            desk.getChamados().clear();
        } catch (UnsupportedOperationException erro) {
            System.out.println("        (a cópia não deixa apagar)");
        }
        conferir("por fora, ninguém apaga a lista", 2, desk.getChamados().size());
        System.out.println(certos + " de " + total + " certos");
    }
}
