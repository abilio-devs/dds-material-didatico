import java.io.IOException;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;

/** Confere a Oficina. Rode: bash rodar.sh ConferePesagem */
public class ConferePesagem {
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

    public static void main(String[] args) throws IOException {
        try {
            Pesagem boa = Pesagem.ler("Rosa;papel;12,5");
            conferir("pessoa", "Rosa", boa.getPessoa());
            conferir("gramas", 12500, boa.getGramas());
        } catch (LinhaInvalida erro) {
            conferir("a linha era boa", "nada", erro.getMessage());
        }
        for (String ruim : new String[] {"Rosa;metal;-3", "Caio;papel", "Bento;papel;sete", "Rosa;isopor;1"}) {
            try {
                Pesagem.ler(ruim);
                conferir("devia recusar <" + ruim + ">", "LinhaInvalida", "nada");
            } catch (LinhaInvalida erro) {
                conferir("recusa <" + ruim + ">", true, !erro.getMessage().isBlank());
            }
        }
        Importador importador = new Importador();
        importador.importar(Path.of("pesagens.txt"));
        conferir("aceitas", 4, importador.getAceitas());
        conferir("recusadas, com o número da linha", "linha 3", importador.getRecusadas().get(0).substring(0, 7));
        conferir("quantas recusadas", 4, importador.getRecusadas().size());
        conferir("vidro", 8400, importador.gramasDe("vidro"));
        try {
            new Importador().importar(Path.of("sumiu.txt"));
            conferir("arquivo que falta", "exceção", "nada");
        } catch (NoSuchFileException erro) {
            conferir("arquivo que falta sobe para o menu", true, true);
        }
        System.out.println(certos + " de " + total + " certos");
    }
}
