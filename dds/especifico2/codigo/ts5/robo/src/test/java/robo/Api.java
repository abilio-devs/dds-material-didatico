package robo;

import static io.restassured.RestAssured.given;

import io.restassured.builder.RequestSpecBuilder;
import io.restassured.http.ContentType;
import io.restassured.response.ValidatableResponse;
import io.restassured.specification.RequestSpecification;
import java.net.URI;
import java.util.List;

/** O que todos os testes usam: onde está a API e como falar com ela. */
class Api {
    static final String ENDERECO = System.getProperty("api", "http://localhost:8092");
    private static final RequestSpecification PEDIDO = preparar();

    /** O robô cria chamados. Por isso, só aceita uma API deste computador. */
    private static RequestSpecification preparar() {
        String maquina = URI.create(ENDERECO).getHost();
        if (!List.of("localhost", "127.0.0.1").contains(maquina)) {
            throw new IllegalStateException("O robô só testa neste computador, e o endereço é " + ENDERECO);
        }
        return new RequestSpecBuilder().setBaseUri(ENDERECO).build();
    }

    static RequestSpecification pedido() {
        return given().spec(PEDIDO);
    }

    static ValidatableResponse abrir(String sala, String problema, String salaInteira, String impede) {
        return pedido().contentType(ContentType.URLENC.withCharset("UTF-8"))
                .formParam("sala", sala).formParam("problema", problema)
                .formParam("salaInteira", salaInteira).formParam("impede", impede)
                .when().post("/api/chamados").then();
    }

    static ValidatableResponse ver(int numero) {
        return pedido().when().get("/api/chamados/{numero}", numero).then();
    }

    static ValidatableResponse agir(int numero, String acao) {
        return pedido().when().post("/api/chamados/{numero}/{acao}", numero, acao).then();
    }

    /** Cria um chamado só deste teste e o leva até a situação pedida. Devolve o número. */
    static int novoEm(String situacao) {
        // TODO: abra um chamado, dê os passos que faltam e devolva o número
        throw new UnsupportedOperationException("escreva o novoEm, no Passo 6");
    }
}
