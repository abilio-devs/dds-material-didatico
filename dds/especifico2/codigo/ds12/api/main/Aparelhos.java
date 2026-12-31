package helpdesk;

import java.util.Optional;
import org.springframework.data.jpa.repository.JpaRepository;

/** Onde os aparelhos moram. */
public interface Aparelhos extends JpaRepository<Aparelho, Integer> {
    Optional<Aparelho> findByChaveAndAtivoTrue(String chave);
}
