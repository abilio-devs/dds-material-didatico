package robo;

import static io.restassured.RestAssured.given;
import static org.hamcrest.Matchers.equalTo;

import org.junit.jupiter.api.Test;

/** O mesmo pedido que você fazia com o curl, em três partes. */
class PrimeiroTest {
    @Test
    void oPrimeiroChamadoEDaBiblioteca() {
        given()
            .baseUri(Api.ENDERECO)
        .when()
            .get("/api/chamados/1")
        .then()
            .statusCode(200)
            .body("sala", equalTo("Biblioteca"));
    }
}
