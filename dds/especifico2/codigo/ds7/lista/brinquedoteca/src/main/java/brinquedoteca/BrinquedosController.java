package brinquedoteca;

import java.util.List;
import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** A brinquedoteca. Num dia bom, funciona. Tem três defeitos na hora de dizer "não". */
@RestController
@RequestMapping("/brinquedos")
public class BrinquedosController {
    private final Prateleira prateleira;

    public BrinquedosController(Prateleira prateleira) {
        this.prateleira = prateleira;
    }

    @GetMapping
    public List<String> livres() {
        return prateleira.livres();
    }

    @PostMapping("/{brinquedo}/emprestar")
    public Map<String, String> emprestar(@PathVariable String brinquedo, @RequestBody Emprestimo pedido) {
        try {
            prateleira.emprestar(brinquedo, pedido.dias());
            return Map.of("detail", "Pode levar!");
        } catch (JaEmprestado erro) {
            return Map.of("detail", erro.getMessage());
        }
    }
}
