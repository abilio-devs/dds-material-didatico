package helpdesk;

import static org.springframework.http.HttpMethod.GET;

import java.util.Map;
import java.util.stream.Stream;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.core.annotation.Order;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.servlet.util.matcher.PathPatternRequestMatcher;
import org.springframework.security.web.util.matcher.OrRequestMatcher;
import org.springframework.security.web.util.matcher.RequestMatcher;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.config.annotation.ViewControllerRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

/** O que a 2.0 precisa para entregar a tela e a API num endereço só. Só vale na hospedagem. */
@Configuration
@Profile("nuvem")
public class CasaNova implements WebMvcConfigurer {
    /** Os endereços que só o React conhece. Para o servidor, todos são a mesma página. */
    private static final String[] TELAS = {"/novo", "/privacidade", "/chamados/{numero}"};
    private static final String[] VITRINE = {"/", "/index.html", "/assets/**", "/novo", "/privacidade", "/manual.html", "/chamados/*", "/api/saude"};

    @Override
    public void addViewControllers(ViewControllerRegistry registro) {
        for (String endereco : TELAS) {
            registro.addViewController(endereco).setViewName("forward:/index.html");
        }
    }

    /** A página de entrada abre sem senha. Os chamados continuam atrás da Seguranca. */
    @Bean
    @Order(1)
    SecurityFilterChain vitrine(HttpSecurity http) throws Exception {
        RequestMatcher[] abertos = Stream.of(VITRINE)
                .map(endereco -> PathPatternRequestMatcher.withDefaults().matcher(GET, endereco))
                .toArray(RequestMatcher[]::new);
        return http.securityMatcher(new OrRequestMatcher(abertos))
                .authorizeHttpRequests(pedidos -> pedidos.anyRequest().permitAll())
                .build();
    }

    /** Responde se está de pé e que versão é. */
    @RestController
    @Profile("nuvem")
    static class Saude {
        @Value("${RENDER_GIT_COMMIT:sem versão}")
        private String commit;

        @GetMapping("/api/saude")
        Map<String, String> saude() {
            return Map.of("situacao", "de pé", "versao", commit);
        }
    }
}
