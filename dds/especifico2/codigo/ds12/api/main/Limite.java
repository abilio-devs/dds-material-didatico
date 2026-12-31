package helpdesk;

import java.time.Clock;
import java.time.Instant;
import java.time.temporal.ChronoUnit;
import java.util.HashMap;
import java.util.Map;
import org.springframework.stereotype.Component;

/** Quantos pedidos cada aparelho pode fazer por minuto. Mora na memória, e zera se a API reiniciar. */
@Component
public class Limite {
    static final int POR_MINUTO = 10;

    private final Clock relogio;
    private final Map<Integer, Integer> contagem = new HashMap<>();
    private Instant minuto = Instant.EPOCH;

    public Limite(Clock relogio) {
        this.relogio = relogio;
    }

    /** Conta mais um pedido. Synchronized: dois pedidos ao mesmo tempo não contam como um só. */
    public synchronized void contar(Integer aparelho) {
        // Passo 6. Se o minuto virou, a contagem recomeça. Depois, soma um para este aparelho.
        // Passou de POR_MINUTO: lança PedidosDemais.
    }
}
