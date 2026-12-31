package van;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

/** A van da escola de dança. Funciona, e está tudo aqui dentro. */
@RestController
public class TudoController {
    private final Map<Integer, String> lugares = new TreeMap<>();
    private final Map<String, Integer> precos = Map.of("centro", 600, "vila", 850, "serra", 1200);
    private final List<String> diario = new ArrayList<>();

    @GetMapping("/lugares")
    public Object lugares() {
        List<Integer> livres = new ArrayList<>();
        for (int numero = 1; numero <= 15; numero++) {
            if (!lugares.containsKey(numero)) {
                livres.add(numero);
            }
        }
        return Map.of("livres", livres);
    }

    @PostMapping("/lugares/{numero}/reservar")
    public Object reservar(@PathVariable int numero, @RequestBody Map<String, Object> corpo) {
        String nome = (String) corpo.get("nome");
        String bairro = (String) corpo.get("bairro");
        boolean aluno = corpo.get("aluno") == Boolean.TRUE;
        if (nome == null || nome.isBlank()) {
            return ResponseEntity.status(400).body("erro 1");
        }
        if (bairro == null || !precos.containsKey(bairro)) {
            return ResponseEntity.status(400).body("erro 2");
        }
        if (numero < 1 || numero > 15) {
            return ResponseEntity.status(404).body("erro 3");
        }
        if (lugares.containsKey(numero)) {
            return ResponseEntity.status(409).body("erro 4");
        }
        int centavos = precos.get(bairro);
        if (aluno) {
            centavos = centavos / 2;
        }
        if (numero <= 3) {
            centavos = centavos + 100;
        }
        lugares.put(numero, nome);
        diario.add(numero + " " + bairro);
        Map<String, Object> resposta = new LinkedHashMap<>();
        resposta.put("numero", numero);
        resposta.put("nome", nome);
        resposta.put("centavos", centavos);
        return ResponseEntity.status(201).body(resposta);
    }
}
