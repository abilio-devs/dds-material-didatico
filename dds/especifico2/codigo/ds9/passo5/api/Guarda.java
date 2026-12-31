package helpdesk;

import java.time.Clock;
import java.time.LocalDateTime;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

/** Cumpre o prazo prometido na tela de privacidade: depois dele, o chamado fica e os nomes saem. */
@Component
public class Guarda {
    static final int MESES = 12;
    private static final Logger DIARIO = LoggerFactory.getLogger(Guarda.class);

    private final Chamados chamados;
    private final Clock relogio;

    public Guarda(Chamados chamados, Clock relogio) {
        this.chamados = chamados;
        this.relogio = relogio;
    }

    @Scheduled(cron = "${guarda.quando}", zone = "America/Sao_Paulo")
    @Transactional
    public void esquecer() {
        int quantos = chamados.esquecerPessoas(LocalDateTime.now(relogio).minusMonths(MESES));
        DIARIO.info("guarda: {} chamados ficaram sem nomes", quantos);
    }
}
