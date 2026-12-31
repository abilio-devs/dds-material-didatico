package helpdesk;

import java.util.Optional;
import org.springframework.data.jpa.repository.JpaRepository;

/** Onde as contas moram. O Spring escreve a consulta a partir do nome do método. */
public interface Contas extends JpaRepository<Conta, Integer> {
    Optional<Conta> findByUsuario(String usuario);
}
