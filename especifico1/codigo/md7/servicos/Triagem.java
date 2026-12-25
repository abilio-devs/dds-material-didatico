// Serviço de triagem em Java. Rode: java Triagem.java
import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class Triagem {
    record Resultado(String prioridade, int horas) { }

    static Resultado triar(boolean salaInteira, boolean impede) {
        if (salaInteira) return new Resultado("alta", 2);
        if (impede) return new Resultado("média", 24);
        return new Resultado("baixa", 120);
    }

    // O Java não traz leitor de JSON. Aqui basta achar true ou false; num sistema, use uma biblioteca.
    static boolean ler(String corpo, String campo) {
        Matcher achado = Pattern.compile("\"" + campo + "\"\\s*:\\s*(true|false)\\b").matcher(corpo);
        if (!achado.find()) throw new IllegalArgumentException(campo + " é true ou false");
        return Boolean.parseBoolean(achado.group(1));
    }

    static void atender(HttpExchange troca) throws IOException {
        String corpo = new String(troca.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
        int codigo = 200;
        String json;
        try {
            Resultado r = triar(ler(corpo, "sala_inteira"), ler(corpo, "impede"));
            json = "{\"prioridade\": \"%s\", \"horas\": %d}".formatted(r.prioridade(), r.horas());
        } catch (IllegalArgumentException erro) {
            codigo = 400;
            json = "{\"erro\": \"%s\"}".formatted(erro.getMessage());
        }
        byte[] saida = json.getBytes(StandardCharsets.UTF_8);
        troca.getResponseHeaders().set("Content-Type", "application/json; charset=utf-8");
        troca.sendResponseHeaders(codigo, saida.length);
        troca.getResponseBody().write(saida);
        troca.close();
    }

    public static void main(String[] args) throws IOException {
        HttpServer servidor = HttpServer.create(new InetSocketAddress("localhost", 8004), 0);
        servidor.createContext("/", Triagem::atender);
        servidor.start();
        System.out.println("Java em http://localhost:8004");
    }
}
