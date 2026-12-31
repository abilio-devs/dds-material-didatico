package helpdesk;

/** A sessão é de uma conta que não vale mais. */
public class ContaDesativada extends RuntimeException {
    public ContaDesativada() {
        super("Esta conta não está ativa.");
    }
}
