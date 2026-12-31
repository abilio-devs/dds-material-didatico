package helpdesk;

/** A mensagem tem o formato certo, e a medida não faz sentido. */
public class AlertaInvalido extends RuntimeException {
    public AlertaInvalido(String motivo) {
        super(motivo);
    }
}
