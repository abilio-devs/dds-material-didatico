package brinquedoteca;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import org.springframework.stereotype.Service;

/** Os brinquedos e por quantos dias cada um está fora. Zero é "está na prateleira". */
@Service
public class Prateleira {
    private final Map<String, Integer> dias = new HashMap<>(Map.of("quebra-cabeca", 0, "carrinho", 0, "pipa", 7));

    public List<String> livres() {
        return dias.keySet().stream().filter(nome -> dias.get(nome) == 0).sorted().toList();
    }

    public void emprestar(String brinquedo, int porQuantosDias) {
        if (!dias.containsKey(brinquedo)) {
            throw new NoSuchElementException("Não temos " + brinquedo + ".");
        }
        if (dias.get(brinquedo) > 0) {
            throw new JaEmprestado(brinquedo);
        }
        dias.put(brinquedo, porQuantosDias);
    }
}
