import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;

/** Faz pedidos ao seu servidor, que precisa estar ligado em http://127.0.0.1:8090 e recém-aberto. */
public class ConfereCaronas {
    private static final HttpClient CLIENTE = HttpClient.newHttpClient();
    private static int certos;
    private static int total;

    static void ver(String nome, int codigo, String trecho, String metodo, String caminho, String corpo) throws Exception {
        total++;
        HttpRequest pedido = HttpRequest.newBuilder(URI.create("http://127.0.0.1:8090" + caminho))
                .method(metodo, BodyPublishers.ofString(corpo)).build();
        HttpResponse<String> resposta = CLIENTE.send(pedido, BodyHandlers.ofString());
        if (resposta.statusCode() == codigo && resposta.body().contains(trecho)) {
            certos++;
            System.out.println("ok: " + nome);
        } else {
            System.out.println("FALTA: " + nome + ": esperava " + codigo + " com " + trecho
                    + " e veio " + resposta.statusCode() + " com " + resposta.body());
        }
    }

    public static void main(String[] args) throws Exception {
        try {
            ver("começa sem caronas", 200, "[]", "GET", "/api/caronas", "");
        } catch (java.net.ConnectException erro) {
            System.out.println("O servidor não está ligado na porta 8090.");
            return;
        }
        ver("oferecer", 201, "\"vagas\":2", "POST", "/api/caronas", "bairro=Vila+Nova&saida=18h&vagas=2");
        ver("sem bairro", 400, "bairro", "POST", "/api/caronas", "bairro=&saida=18h&vagas=2");
        ver("cinco vagas é demais", 400, "vagas", "POST", "/api/caronas", "bairro=Centro&saida=18h&vagas=5");
        ver("vagas com letras", 400, "vagas", "POST", "/api/caronas", "bairro=Centro&saida=18h&vagas=duas");
        ver("primeira reserva", 200, "\"vagas\":1", "POST", "/api/caronas/1/reservar", "");
        ver("segunda reserva", 200, "\"vagas\":0", "POST", "/api/caronas/1/reservar", "");
        ver("carro cheio", 409, "erro", "POST", "/api/caronas/1/reservar", "");
        ver("carona que não existe", 404, "erro", "POST", "/api/caronas/7/reservar", "");
        ver("só a carona certa entrou", 200, "[{\"numero\":1,", "GET", "/api/caronas", "");
        System.out.println(certos + " de " + total);
    }
}
