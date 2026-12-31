package robo;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTimeout;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;
import org.junit.jupiter.api.Test;

class EsperarTest {
    @Test
    void jaEstaProntoNaoEspera() {
        assertTimeout(Duration.ofMillis(200), () -> assertTrue(Esperar.ate(() -> true, Duration.ofSeconds(5))));
    }

    @Test
    void ficaProntoNaTerceiraVez() {
        AtomicInteger vezes = new AtomicInteger();
        assertTrue(Esperar.ate(() -> vezes.incrementAndGet() == 3, Duration.ofSeconds(5)));
    }

    @Test
    void desisteQuandoOTempoAcaba() {
        assertTimeout(Duration.ofSeconds(2), () -> assertFalse(Esperar.ate(() -> false, Duration.ofMillis(300))));
    }

    @Test
    void perguntaQueDaErroContaComoAindaNao() {
        AtomicInteger vezes = new AtomicInteger();
        assertTrue(Esperar.ate(() -> {
            if (vezes.incrementAndGet() < 3) {
                throw new IllegalStateException("a API ainda não ligou");
            }
            return true;
        }, Duration.ofSeconds(5)));
    }
}
