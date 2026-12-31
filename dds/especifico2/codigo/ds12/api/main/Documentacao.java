package helpdesk;

import io.swagger.v3.oas.models.Components;
import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.info.Info;
import io.swagger.v3.oas.models.security.SecurityScheme;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/** A capa do contrato. O resto o springdoc lê do código. */
@Configuration
public class Documentacao {
    static final String CHAVE = "chave do aparelho";

    @Bean
    OpenAPI contrato() {
        return new OpenAPI()
                .info(new Info().title("Help Desk da escola").version("2.1.0")
                        .description("Pessoas entram pela tela e usam o cookie da sessão. Aparelhos usam uma chave."))
                .components(new Components().addSecuritySchemes(CHAVE, new SecurityScheme()
                        .type(SecurityScheme.Type.APIKEY).in(SecurityScheme.In.HEADER)
                        .name(PortaDosAparelhos.CABECALHO)));
    }
}
