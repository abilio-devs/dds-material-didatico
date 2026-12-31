package helpdesk;

/** Ninguém abriu um chamado com este número. */
public class ChamadoNaoExiste extends RuntimeException {
    public ChamadoNaoExiste(int numero) {
        super("O chamado " + numero + " não existe.");
    }
}
