import java.time.LocalDateTime;

/** Confere os Passos 1 e 3. Rode: bash rodar.sh ConfereErros */
public class ConfereErros {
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
        HelpDesk desk = new HelpDesk();
        Chamado um = desk.abrir("Lab 2", "Sem internet", "alta", LocalDateTime.of(2027, 3, 8, 8, 0));
        conferir("a entrada encerrada explica", "a entrada acabou", new EntradaEncerrada().getMessage());
        conferir("e não obriga ninguém a tratar", true, RuntimeException.class.isAssignableFrom(EntradaEncerrada.class));
        conferir("não encontrado obriga", false, RuntimeException.class.isAssignableFrom(ChamadoNaoEncontrado.class));
        try {
            conferir("pega o 1", true, desk.pegar(1) == um);
            desk.pegar(9);
            conferir("o 9 devia interromper", "exceção", "nada");
        } catch (ChamadoNaoEncontrado erro) {
            conferir("a mensagem traz o número", "não existe o chamado 9", erro.getMessage());
        }
        conferir("o buscar continua devolvendo null", true, desk.buscar(9) == null);
        System.out.println(certos + " de " + total + " certos");
    }
}
