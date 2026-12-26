import static org.junit.jupiter.api.Assertions.assertAll;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.file.Files;
import java.nio.file.Path;
import java.sql.SQLException;
import java.time.LocalDateTime;
import java.util.List;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** Liga o servidor numa porta livre e faz pedidos de verdade, sem navegador. */
class ServidorTest {
    private static final String CERTO = "sala=Lab+2&problema=Sem+internet&salaInteira=s&impede=n";

    @TempDir
    Path pasta;
    private LocalDateTime agora = LocalDateTime.of(2027, 6, 9, 8, 0);
    private Servidor servidor;
    private HttpClient cliente;

    @BeforeEach
    void ligar() throws IOException {
        ligarCom(new ChamadosNaMemoria());
    }

    private void ligarCom(Chamados chamados) throws IOException {
        servidor = new Servidor(new HelpDesk(new SemAviso(), chamados), new Tecnico("T03", "Carla"),
                new Registro(pasta.resolve("registro.log")), () -> agora, 0);
        servidor.ligar();
        cliente = HttpClient.newHttpClient();
    }

    @AfterEach
    void desligar() {
        servidor.desligar();
        cliente.close();
    }

    private HttpResponse<String> pedir(String metodo, String caminho, String corpo)
            throws IOException, InterruptedException {
        HttpRequest pedido = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + servidor.getPorta() + caminho))
                .method(metodo, BodyPublishers.ofString(corpo)).build();
        return cliente.send(pedido, BodyHandlers.ofString());
    }

    @Test
    void listaVazia() throws Exception {
        HttpResponse<String> resposta = pedir("GET", "/api/chamados", "");
        assertAll(
                () -> assertEquals(200, resposta.statusCode()),
                () -> assertEquals("[]", resposta.body()),
                () -> assertTrue(resposta.headers().firstValue("Content-Type").orElse("").startsWith("application/json")));
    }

    @Test
    void abreEDevolveOChamado() throws Exception {
        HttpResponse<String> resposta = pedir("POST", "/api/chamados", CERTO);
        assertEquals(201, resposta.statusCode());
        assertEquals("{\"numero\":1,\"sala\":\"Lab 2\",\"problema\":\"Sem internet\",\"prioridade\":\"alta\","
                + "\"situacao\":\"ABERTO\",\"tecnico\":null,\"abertoEm\":\"2027-06-09T08:00\","
                + "\"venceEm\":\"2027-06-09T10:00\",\"atrasado\":false}", resposta.body());
        assertEquals("[" + resposta.body() + "]", pedir("GET", "/api/chamados", "").body());
    }

    @Test
    void oServidorConfereMesmoSemAPagina() throws Exception {
        HttpResponse<String> resposta = pedir("POST", "/api/chamados", "sala=+++&problema=oi");
        assertEquals(400, resposta.statusCode());
        for (String campo : List.of("sala", "problema", "salaInteira", "impede")) {
            assertTrue(resposta.body().contains("\"" + campo + "\":"), campo);
        }
        assertEquals("[]", pedir("GET", "/api/chamados", "").body());
    }

    @Test
    void oAtrasoVemPronto() throws Exception {
        pedir("POST", "/api/chamados", CERTO);
        agora = agora.plusHours(3);
        assertTrue(pedir("GET", "/api/chamados/1", "").body().contains("\"atrasado\":true"));
    }

    @Test
    void cicloCompleto() throws Exception {
        pedir("POST", "/api/chamados", CERTO);
        assertTrue(pedir("POST", "/api/chamados/1/assumir", "").body().contains("\"tecnico\":\"Carla\""));
        assertTrue(pedir("POST", "/api/chamados/1/resolver", "").body().contains("RESOLVIDO"));
        assertTrue(pedir("POST", "/api/chamados/1/confirmar", "").body().contains("FECHADO"));
    }

    @Test
    void assumirDuasVezesEConflito() throws Exception {
        pedir("POST", "/api/chamados", CERTO);
        pedir("POST", "/api/chamados/1/assumir", "");
        assertEquals(409, pedir("POST", "/api/chamados/1/assumir", "").statusCode());
    }

    @Test
    void oQueNaoExiste() throws Exception {
        assertEquals(404, pedir("GET", "/api/chamados/99", "").statusCode());
        assertEquals(404, pedir("GET", "/api/chamados/abc", "").statusCode());
        assertEquals(404, pedir("GET", "/api/salas", "").statusCode());
        assertEquals(405, pedir("DELETE", "/api/chamados", "").statusCode());
    }

    @Test
    void falhaDoBancoNaoContaSegredo() throws Exception {
        servidor.desligar();
        cliente.close();
        ligarCom(new ChamadosNaMemoria() {
            @Override
            public List<Chamado> listar() {
                throw new BancoFalhou("listar chamados", new SQLException("senha errada de neondb_owner", "28P01"));
            }
        });
        HttpResponse<String> resposta = pedir("GET", "/api/chamados", "");
        assertEquals(503, resposta.statusCode());
        assertFalse(resposta.body().contains("28P01") || resposta.body().contains("neondb_owner"), resposta.body());
        assertTrue(Files.readString(pasta.resolve("registro.log")).contains("28P01"));
    }
}
