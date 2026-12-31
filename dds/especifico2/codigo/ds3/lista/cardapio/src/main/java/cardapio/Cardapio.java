package cardapio;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import org.springframework.stereotype.Component;

/** Guarda os pratos na memória. */
@Component
public class Cardapio {
    private final List<Prato> pratos = new ArrayList<>();

    public Cardapio() {
        incluir("Pastel de queijo", 900, 310);
        incluir("Milho na manteiga", 700, 180);
    }

    public Prato incluir(String nome, int preco, int custo) {
        Prato prato = new Prato(pratos.size() + 1, nome, preco, custo);
        pratos.add(prato);
        return prato;
    }

    public List<Prato> listar() {
        return List.copyOf(pratos);
    }

    public Optional<Prato> buscar(int numero) {
        return pratos.stream().filter(prato -> prato.numero() == numero).findFirst();
    }
}
