package helpdesk;

import java.security.Principal;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

/** Diz à tela quem está na sessão. */
@RestController
public class EuController {
    private final Contas contas;

    public EuController(Contas contas) {
        this.contas = contas;
    }

    /** O que a tela pode saber de uma conta. A senha não está aqui, nem embaralhada. */
    public record Eu(String usuario, String nome, Papel papel) {
    }

    @GetMapping("/api/eu")
    public Eu eu(Principal quem) {
        Conta conta = contas.findByUsuario(quem.getName()).orElseThrow();
        return new Eu(conta.getUsuario(), conta.getNome(), conta.getPapel());
    }
}
