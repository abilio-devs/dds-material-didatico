package helpdesk;

import java.time.Clock;
import java.time.Duration;
import java.time.LocalDateTime;
import java.time.OffsetDateTime;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;
import java.util.List;
import java.util.Locale;
import java.util.Optional;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/** Recebe o aviso de um aparelho e abre o chamado, se ainda não houver um em andamento. */
@Service
public class Alertas {
    private static final List<Situacao> EM_ANDAMENTO = List.of(Situacao.ABERTO, Situacao.EM_ATENDIMENTO);
    private static final Duration FOLGA = Duration.ofMinutes(2);
    private static final Duration VELHO = Duration.ofHours(24);
    private static final DateTimeFormatter HORA = DateTimeFormatter.ofPattern("HH:mm");

    private final Chamados chamados;
    private final Triagens triagens;
    private final ApplicationEventPublisher avisar;
    private final Clock relogio;

    public Alertas(Chamados chamados, Triagens triagens, ApplicationEventPublisher avisar, Clock relogio) {
        this.chamados = chamados;
        this.triagens = triagens;
        this.avisar = avisar;
        this.relogio = relogio;
    }

    @Transactional
    public AlertaResposta receber(Alerta alerta, Aparelho aparelho) {
        conferirHora(alerta.medidoEm());
        // Passo 5. Se este aparelho tem um chamado em andamento, a resposta é ele, com novo = false.
        // Se não tem: decide a prioridade (afeta a sala inteira e não impede ninguém), salva, conta o fato
        // com o autor "aparelho 1" e responde com novo = true.
        throw new UnsupportedOperationException("falta escrever");
    }

    /** O relógio do sensor pode estar errado. Uma medida do futuro, ou de anteontem, não abre chamado. */
    private void conferirHora(OffsetDateTime medidoEm) {
        OffsetDateTime agora = OffsetDateTime.now(relogio);
        if (medidoEm.isAfter(agora.plus(FOLGA)) || medidoEm.isBefore(agora.minus(VELHO))) {
            throw new AlertaInvalido("A hora da medida não bate com a de agora. Confira o relógio do aparelho.");
        }
    }

    private String contar(Alerta alerta) {
        String hora = HORA.format(alerta.medidoEm().atZoneSameInstant(relogio.getZone()));
        return String.format(Locale.of("pt", "BR"), "Calor: %.1f °C às %s. O limite é %.1f °C.",
                alerta.valor(), hora, alerta.limite());
    }
}
