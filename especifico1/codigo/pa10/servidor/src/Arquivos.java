import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpHandler;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Map;

/** Entrega as páginas que estão numa pasta, e nada fora dela. */
public class Arquivos implements HttpHandler {
    private static final Map<String, String> TIPOS = Map.of(
            "html", "text/html; charset=utf-8",
            "css", "text/css; charset=utf-8",
            "js", "text/javascript; charset=utf-8",
            "svg", "image/svg+xml",
            "png", "image/png");

    private final Path raiz;

    public Arquivos(Path raiz) {
        this.raiz = raiz.toAbsolutePath().normalize();
    }

    @Override
    public void handle(HttpExchange troca) throws IOException {
        String caminho = troca.getRequestURI().getPath();
        if (caminho.equals("/")) {
            caminho = "/fila.html";
        }
        Path arquivo = raiz.resolve(caminho.substring(1)).normalize();
        String tipo = TIPOS.get(caminho.substring(caminho.lastIndexOf('.') + 1));
        boolean pode = arquivo.startsWith(raiz) && tipo != null && Files.isRegularFile(arquivo);

        int codigo = pode ? 200 : 404;
        byte[] corpo = pode ? Files.readAllBytes(arquivo)
                : "Não achei essa página.".getBytes(StandardCharsets.UTF_8);
        troca.getResponseHeaders().set("Content-Type", pode ? tipo : "text/plain; charset=utf-8");
        troca.getResponseHeaders().set("X-Content-Type-Options", "nosniff");
        troca.getResponseHeaders().set("Cache-Control", "no-cache");
        try (troca) {
            troca.sendResponseHeaders(codigo, corpo.length);
            troca.getResponseBody().write(corpo);
        }
    }
}
