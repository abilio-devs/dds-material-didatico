package helpdesk;

import java.time.LocalDateTime;

/** O que a API conta de cada passo. */
public record PassoResposta(Acao acao, LocalDateTime quando) {
}
