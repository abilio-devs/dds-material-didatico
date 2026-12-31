package cardapio;

import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

/** Os endereços de /api/pratos. Compila e liga, mas tem três defeitos. */
@RestController
@RequestMapping("/api/pratos")
public class CardapioController {
    private final Cardapio cardapio;

    public CardapioController(Cardapio cardapio) {
        this.cardapio = cardapio;
    }

    @GetMapping
    public List<Prato> listar() {
        return cardapio.listar();
    }

    @GetMapping("/{numero}")
    public Prato mostrar(@PathVariable int numero) {
        return cardapio.buscar(numero).get();
    }

    @PostMapping
    public Prato incluir(@RequestBody NovoPrato novo) {
        return cardapio.incluir(novo.nome(), novo.preco(), novo.custo());
    }
}
