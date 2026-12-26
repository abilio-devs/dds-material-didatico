import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

class JsonTest {
    @Test
    void valoresSimples() {
        assertEquals("[null,41,true,\"alta\"]", Json.de(Arrays.asList(null, 41, true, "alta")));
    }

    @Test
    void mapaDentroDeLista() {
        Map<String, Object> campos = new LinkedHashMap<>();
        campos.put("numero", 41);
        campos.put("sala", "Lab 2");
        assertEquals("[{\"numero\":41,\"sala\":\"Lab 2\"}]", Json.de(List.of(campos)));
    }

    @Test
    void aspasBarrasEQuebrasSaoProtegidas() {
        assertEquals("\"diz \\\"erro\\\"\"", Json.de("diz \"erro\""));
        assertEquals("\"C:\\\\temp\"", Json.de("C:\\temp"));
        assertEquals("\"uma\\nduas\\u0009\"", Json.de("uma\nduas\t"));
    }

    @Test
    void acentosPassam() {
        assertEquals("\"média, não liga\"", Json.de("média, não liga"));
    }
}
