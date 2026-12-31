package deposito;

import static org.springframework.http.HttpStatus.NO_CONTENT;
import static org.springframework.http.HttpStatus.UNAUTHORIZED;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.core.userdetails.User;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.security.crypto.factory.PasswordEncoderFactories;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.authentication.HttpStatusEntryPoint;
import org.springframework.security.web.authentication.logout.HttpStatusReturningLogoutSuccessHandler;

/** Quem entra e como. */
@Configuration
public class Seguranca {

    @Bean
    SecurityFilterChain porta(HttpSecurity http) throws Exception {
        return http
                .authorizeHttpRequests(pedidos -> pedidos
                        .requestMatchers("/error", "/", "/index.html", "/tela.js", "/tela.css").permitAll()
                        .anyRequest().authenticated())
                .formLogin(login -> login
                        .loginProcessingUrl("/api/entrar")
                        .usernameParameter("usuario")
                        .passwordParameter("senha")
                        .successHandler((pedido, resposta, quem) -> resposta.setStatus(NO_CONTENT.value()))
                        .failureHandler((pedido, resposta, erro) -> resposta.setStatus(UNAUTHORIZED.value())))
                .logout(saida -> saida
                        .logoutUrl("/api/sair")
                        .logoutSuccessHandler(new HttpStatusReturningLogoutSuccessHandler(NO_CONTENT)))
                .exceptionHandling(erros -> erros
                        .authenticationEntryPoint(new HttpStatusEntryPoint(UNAUTHORIZED)))
                .csrf(csrf -> csrf.spa())
                .build();
    }

    /** A receita que embaralha a senha. Hoje é o bcrypt, e o prefixo permite trocar um dia. */
    @Bean
    PasswordEncoder embaralhador() {
        return PasswordEncoderFactories.createDelegatingPasswordEncoder();
    }

    /** Ensina ao Spring onde as nossas contas estão. */
    @Bean
    UserDetailsService procurador(Contas contas) {
        return usuario -> contas.findByUsuario(usuario)
                .map(conta -> User.withUsername(conta.getUsuario())
                        .password(conta.getSenha())
                        .roles("ALMOXARIFE")
                        .build())
                .orElseThrow(() -> new UsernameNotFoundException("conta não encontrada"));
    }
}
