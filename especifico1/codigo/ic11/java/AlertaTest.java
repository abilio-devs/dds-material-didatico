import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.file.Path;
import java.time.LocalDateTime;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** O alerta do sensor vira chamado, e um só. Copie para a pasta teste do HelpDesk. */
class AlertaTest {
    private static final LocalDateTime AGORA = LocalDateTime.of(2027, 8, 9, 14, 0);
    private static final Tecnico CARLA = new Tecnico("T03", "Carla");

    @TempDir
    Path pasta;
    private final HelpDesk desk = new HelpDesk();
    private Servidor servidor;
    private HttpClient cliente;

    @BeforeEach
    void ligar() throws IOException {
        servidor = new Servidor(desk, CARLA, new Registro(pasta.resolve("registro.log")), () -> AGORA, 0);
        servidor.ligar();
        cliente = HttpClient.newHttpClient();
    }

    @AfterEach
    void desligar() {
        servidor.desligar();
        cliente.close();
    }

    private HttpResponse<String> pedir(String metodo, String corpo) throws IOException, InterruptedException {
        URI endereco = URI.create("http://127.0.0.1:" + servidor.getPorta() + "/api/alertas");
        return cliente.send(HttpRequest.newBuilder(endereco).method(metodo, BodyPublishers.ofString(corpo)).build(),
                BodyHandlers.ofString());
    }

    @Test
    void oAlertaViraChamadoDePrioridadeAlta() throws Exception {
        HttpResponse<String> resposta = pedir("POST", "sala=Lab+2&valor=29%2C6+%C2%B0C");
        assertEquals(201, resposta.statusCode());
        Chamado aberto = desk.getChamados().getFirst();
        assertEquals("Lab 2", aberto.getSala());
        assertEquals("Alerta do sensor: 29,6 °C", aberto.getProblema());
        assertEquals("alta", aberto.getPrioridade());
    }

    @Test
    void oSegundoAlertaDaMesmaSalaDevolveOMesmoChamado() throws Exception {
        pedir("POST", "sala=Lab+2&valor=29");
        assertEquals(200, pedir("POST", "sala=Lab+2&valor=30").statusCode());
        assertEquals(1, desk.getChamados().size());
    }

    @Test
    void outraSalaGanhaOutroChamado() throws Exception {
        pedir("POST", "sala=Lab+2&valor=29");
        assertEquals(201, pedir("POST", "sala=Lab+3&valor=29").statusCode());
    }

    @Test
    void oChamadoDeUmaPessoaNaoEscondeOAlerta() throws Exception {
        desk.abrir("Lab 2", "O projetor não liga", "média", AGORA);
        assertEquals(201, pedir("POST", "sala=Lab+2&valor=29").statusCode());
    }

    @Test
    void depoisDeResolvidoOProximoAlertaAbreOutro() throws Exception {
        pedir("POST", "sala=Lab+2&valor=29");
        Chamado primeiro = desk.getChamados().getFirst();
        primeiro.assumir(CARLA);
        assertEquals(200, pedir("POST", "sala=Lab+2&valor=29").statusCode());
        primeiro.resolver(CARLA, AGORA);
        assertEquals(201, pedir("POST", "sala=Lab+2&valor=30").statusCode());
    }

    @Test
    void semSalaOuSemValorERecusado() throws Exception {
        HttpResponse<String> resposta = pedir("POST", "sala=+&valor=");
        assertEquals(400, resposta.statusCode());
        assertTrue(resposta.body().contains("\"sala\"") && resposta.body().contains("\"valor\""));
        assertEquals(405, pedir("GET", "").statusCode());
        assertEquals(0, desk.getChamados().size());
    }
}
