package van;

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
import org.springframework.test.web.servlet.ResultActions;

/** A rede de proteção: o que a van faz hoje tem de continuar igual depois da arrumação. */
@SpringBootTest
@AutoConfigureMockMvc
@DirtiesContext(classMode = DirtiesContext.ClassMode.AFTER_EACH_TEST_METHOD)
class RedeTest {
    @Autowired
    private MockMvc api;

    private ResultActions reservar(int numero, String json) throws Exception {
        return api.perform(post("/lugares/" + numero + "/reservar")
                .contentType(MediaType.APPLICATION_JSON).content(json));
    }

    @Test
    void comecaCom15Livres() throws Exception {
        api.perform(get("/lugares")).andExpect(jsonPath("$.livres.length()").value(15));
    }

    @Test
    void reservaEOcupa() throws Exception {
        reservar(7, "{\"nome\": \"Bia\", \"bairro\": \"vila\", \"aluno\": false}")
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.nome").value("Bia"))
                .andExpect(jsonPath("$.centavos").value(850));
        api.perform(get("/lugares")).andExpect(jsonPath("$.livres.length()").value(14));
    }

    @Test
    void alunoPagaMeiaMasOLugarDaFrenteTemTaxaInteira() throws Exception {
        reservar(3, "{\"nome\": \"Bia\", \"bairro\": \"serra\", \"aluno\": true}")
                .andExpect(jsonPath("$.centavos").value(700));
        reservar(4, "{\"nome\": \"Caio\", \"bairro\": \"serra\", \"aluno\": true}")
                .andExpect(jsonPath("$.centavos").value(600));
    }

    @Test
    void lugarOcupadoDevolve409() throws Exception {
        reservar(7, "{\"nome\": \"Bia\", \"bairro\": \"vila\"}");
        reservar(7, "{\"nome\": \"Caio\", \"bairro\": \"centro\"}").andExpect(status().isConflict());
    }

    @Test
    void lugarQueNaoExisteDevolve404() throws Exception {
        reservar(16, "{\"nome\": \"Bia\", \"bairro\": \"vila\"}").andExpect(status().isNotFound());
    }

    @Test
    void semNomeOuBairroDevolve400ENadaMuda() throws Exception {
        reservar(7, "{\"nome\": \" \", \"bairro\": \"vila\"}").andExpect(status().isBadRequest());
        reservar(7, "{\"nome\": \"Bia\", \"bairro\": \"lua\"}").andExpect(status().isBadRequest());
        api.perform(get("/lugares")).andExpect(jsonPath("$.livres.length()").value(15));
    }
}
