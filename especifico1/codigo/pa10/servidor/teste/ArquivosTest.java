import static org.junit.jupiter.api.Assertions.assertEquals;

import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

class ArquivosTest {
    @TempDir
    Path pasta;
    private HttpServer servidor;

    @BeforeEach
    void ligar() throws IOException {
        Files.createDirectory(pasta.resolve("web"));
        Files.writeString(pasta.resolve("web/fila.html"), "<h1>Fila</h1>");
        Files.writeString(pasta.resolve("web/segredo.properties"), "password=x");
        Files.writeString(pasta.resolve("fora.html"), "fora da pasta");
        servidor = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        servidor.createContext("/", new Arquivos(pasta.resolve("web")));
        servidor.start();
    }

    @AfterEach
    void desligar() {
        servidor.stop(0);
    }

    private HttpResponse<String> pedir(String caminho) throws IOException, InterruptedException {
        try (HttpClient cliente = HttpClient.newHttpClient()) {
            URI endereco = URI.create("http://127.0.0.1:" + servidor.getAddress().getPort() + caminho);
            return cliente.send(HttpRequest.newBuilder(endereco).build(), BodyHandlers.ofString());
        }
    }

    @Test
    void aRaizMostraAFila() throws Exception {
        assertEquals("<h1>Fila</h1>", pedir("/").body());
    }

    @Test
    void naoSaiDaPasta() throws Exception {
        assertEquals(404, pedir("/../fora.html").statusCode());
        assertEquals(404, pedir("/%2e%2e/fora.html").statusCode());
    }

    @Test
    void soEntregaTiposConhecidos() throws Exception {
        assertEquals(404, pedir("/segredo.properties").statusCode());
        assertEquals(404, pedir("/nada.html").statusCode());
    }
}
