package helpdesk;

import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.util.HashMap;
import java.util.Map;

/** Quantas vezes cada conta errou a senha em seguida. Mora na memória, e zera se a API reiniciar. */
public class Tentativas {
    static final int DE_GRACA = 5;
    static final Duration MAIOR_ESPERA = Duration.ofMinutes(15);

    private record Erros(int seguidos, Instant ate) { }

    private final Clock relogio;
    private final Map<String, Erros> erros = new HashMap<>();

    public Tentativas(Clock relogio) {
        this.relogio = relogio;
    }

    /** Quanto falta para esta conta poder tentar de novo. Zero, se já pode. */
    public synchronized Duration falta(String usuario) {
        throw new UnsupportedOperationException("escreva no Passo 7");
    }

    /** Mais um erro. No quinto, espera 1 minuto. Depois 2, 4, 8, até o máximo de 15. */
    public synchronized void errou(String usuario) {
        throw new UnsupportedOperationException("escreva no Passo 7");
    }

    /** Entrou: a contagem dela acaba. */
    public synchronized void acertou(String usuario) {
        throw new UnsupportedOperationException("escreva no Passo 7");
    }

    /** “Ana ” e “ana” são a mesma conta. */
    private static String chave(String usuario) {
        return usuario == null ? "" : usuario.trim().toLowerCase();
    }

    /** Esquece quem pode tentar há mais de uma hora, para a memória não crescer sem fim. */
    private void limpar(Instant agora) {
        erros.values().removeIf(e -> e.ate().isBefore(agora.minus(Duration.ofHours(1))));
    }
}
