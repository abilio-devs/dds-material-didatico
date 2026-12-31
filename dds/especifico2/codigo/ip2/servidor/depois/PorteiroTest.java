import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.time.LocalDateTime;
import java.util.Base64;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** Bate na porta sem senha, com a senha errada e com a certa. */
class PorteiroTest {
    @TempDir
    Path pasta;
    private Servidor servidor;
    private HttpClient cliente;

    @BeforeEach
    void ligar() throws IOException {
        servidor = new Servidor(new HelpDesk(new SemAviso(), new ChamadosNaMemoria()), new Tecnico("T03", "Carla"),
                new Registro(pasta.resolve("registro.log")), () -> LocalDateTime.of(2027, 4, 14, 8, 0),
                new InetSocketAddress("127.0.0.1", 0), new Porteiro("piloto", "maçã-azul-7"));
        servidor.ligar();
        cliente = HttpClient.newHttpClient();
    }

    @AfterEach
    void desligar() {
        servidor.desligar();
        cliente.close();
    }

    private HttpResponse<String> pedir(String caminho, String acesso) throws Exception {
        HttpRequest.Builder pedido = HttpRequest.newBuilder(
                URI.create("http://127.0.0.1:" + servidor.getPorta() + caminho));
        if (acesso != null) {
            pedido.header("Authorization",
                    "Basic " + Base64.getEncoder().encodeToString(acesso.getBytes(StandardCharsets.UTF_8)));
        }
        return cliente.send(pedido.build(), BodyHandlers.ofString());
    }

    @Test
    void semSenhaNaoVeAPaginaNemOsDados() throws Exception {
        assertEquals(401, pedir("/", null).statusCode());
        assertEquals(401, pedir("/api/chamados", null).statusCode());
    }

    @Test
    void senhaOuUsuarioErradoNaoEntra() throws Exception {
        assertEquals(401, pedir("/api/chamados", "piloto:maca-azul-7").statusCode());
        assertEquals(401, pedir("/api/chamados", "outro:maçã-azul-7").statusCode());
    }

    @Test
    void comASenhaEntra() throws Exception {
        assertEquals(200, pedir("/api/chamados", "piloto:maçã-azul-7").statusCode());
    }

    @Test
    void aSaudeRespondeSemSenhaESemContarNada() throws Exception {
        HttpResponse<String> resposta = pedir("/saude", null);
        assertEquals(200, resposta.statusCode());
        assertFalse(resposta.body().contains("chamado"));
    }
}
