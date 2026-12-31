package helpdesk;

import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;

/** Onde a história dos chamados mora. */
public interface Passos extends JpaRepository<Passo, Integer> {
    List<Passo> findByChamadoOrderById(Integer chamado);
}
