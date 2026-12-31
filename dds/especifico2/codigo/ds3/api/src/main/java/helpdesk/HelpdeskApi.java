package helpdesk;

import java.time.Clock;
import java.time.ZoneId;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

/** Liga a API do help desk. */
@SpringBootApplication
public class HelpdeskApi {
    public static void main(String[] args) {
        SpringApplication.run(HelpdeskApi.class, args);
    }

    /** A hora do help desk é a de Brasília, mesmo que o servidor fique em outro país. */
    @Bean
    Clock relogio() {
        return Clock.system(ZoneId.of("America/Sao_Paulo"));
    }
}
