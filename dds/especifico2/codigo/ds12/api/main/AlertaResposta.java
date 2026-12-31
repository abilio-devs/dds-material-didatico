package helpdesk;

/** O que o sensor recebe de volta. Só o que ele precisa para saber que foi ouvido. */
public record AlertaResposta(Integer chamado, boolean novo) {
}
