package brinquedoteca;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.test.annotation.DirtiesContext;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.ResultActions;

@SpringBootTest
@AutoConfigureMockMvc
@DirtiesContext(classMode = DirtiesContext.ClassMode.AFTER_EACH_TEST_METHOD)
class BrinquedosTest {
    @Autowired
    private MockMvc api;

    private ResultActions emprestar(String brinquedo, int dias) throws Exception {
        return api.perform(post("/brinquedos/" + brinquedo + "/emprestar")
                .contentType(MediaType.APPLICATION_JSON).content("{\"dias\": " + dias + "}"));
    }

    @Test
    void mostraOsLivres() throws Exception {
        api.perform(get("/brinquedos")).andExpect(content().json("[\"carrinho\", \"quebra-cabeca\"]"));
    }

    @Test
    void emprestaETiraDaLista() throws Exception {
        emprestar("carrinho", 7).andExpect(status().isOk());
        api.perform(get("/brinquedos")).andExpect(content().json("[\"quebra-cabeca\"]"));
    }

    @Test
    void oQueEstaForaDevolve409() throws Exception {
        emprestar("pipa", 3)
                .andExpect(status().isConflict())
                .andExpect(jsonPath("$.detail").value("pipa já está emprestado."));
    }

    @Test
    void oQueNaoExisteDevolve404() throws Exception {
        emprestar("foguete", 3)
                .andExpect(status().isNotFound())
                .andExpect(jsonPath("$.detail").value("Não temos foguete."));
    }

    @Test
    void trezentosDiasSaoRecusadosENadaMuda() throws Exception {
        emprestar("carrinho", 300).andExpect(status().isBadRequest());
        api.perform(get("/brinquedos")).andExpect(content().json("[\"carrinho\", \"quebra-cabeca\"]"));
    }
}
