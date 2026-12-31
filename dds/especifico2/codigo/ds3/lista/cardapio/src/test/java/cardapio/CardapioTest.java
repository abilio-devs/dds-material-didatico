package cardapio;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.test.annotation.DirtiesContext;
import org.springframework.test.web.servlet.MockMvc;


@SpringBootTest
@AutoConfigureMockMvc
@DirtiesContext(classMode = DirtiesContext.ClassMode.BEFORE_EACH_TEST_METHOD)
class CardapioTest {
    private static final String TAPIOCA = """
            {"nome": "Tapioca", "preco": 1100, "custo": 400}
            """;

    @Autowired
    private MockMvc api;

    @Test
    void listaOsPratos() throws Exception {
        api.perform(get("/api/pratos")).andExpect(status().isOk())
                .andExpect(jsonPath("$[0].nome").value("Pastel de queijo"));
    }

    @Test
    void mostraUmPrato() throws Exception {
        api.perform(get("/api/pratos/2")).andExpect(status().isOk())
                .andExpect(jsonPath("$.preco").value(700));
    }

    @Test
    void pratoQueNaoExisteDevolve404() throws Exception {
        api.perform(get("/api/pratos/90")).andExpect(status().isNotFound());
    }

    @Test
    void incluirDevolve201() throws Exception {
        api.perform(post("/api/pratos").contentType(MediaType.APPLICATION_JSON).content(TAPIOCA))
                .andExpect(status().isCreated()).andExpect(jsonPath("$.numero").value(3));
    }

    @Test
    void oCustoNaoSaiDaCozinha() throws Exception {
        api.perform(get("/api/pratos")).andExpect(jsonPath("$[0].custo").doesNotExist());
        api.perform(get("/api/pratos/1")).andExpect(jsonPath("$.custo").doesNotExist());
        api.perform(post("/api/pratos").contentType(MediaType.APPLICATION_JSON).content(TAPIOCA))
                .andExpect(jsonPath("$.custo").doesNotExist());
    }
}
