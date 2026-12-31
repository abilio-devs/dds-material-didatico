package helpdesk;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.time.Duration;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.security.web.servlet.util.matcher.PathPatternRequestMatcher;
import org.springframework.security.web.util.matcher.RequestMatcher;
import org.springframework.web.filter.OncePerRequestFilter;

/** Fica antes da conferência da senha. Quem errou demais espera, mesmo que agora a senha esteja certa. */
public class PortaDasTentativas extends OncePerRequestFilter {
    /** O mesmo tipo de comparação que o Spring usa. Comparar o texto do endereço deixaria passar "/api/%65ntrar". */
    private static final RequestMatcher ENTRADA =
            PathPatternRequestMatcher.withDefaults().matcher(HttpMethod.POST, "/api/entrar");

    private final Tentativas tentativas;

    public PortaDasTentativas(Tentativas tentativas) {
        this.tentativas = tentativas;
    }

    @Override
    protected boolean shouldNotFilter(HttpServletRequest pedido) {
        return !ENTRADA.matches(pedido);
    }

    @Override
    protected void doFilterInternal(HttpServletRequest pedido, HttpServletResponse resposta, FilterChain resto)
            throws ServletException, IOException {
        Duration falta = tentativas.falta(pedido.getParameter("usuario"));
        if (falta.isZero()) {
            resto.doFilter(pedido, resposta);
            return;
        }
        long minutos = falta.plusSeconds(59).toMinutes();
        resposta.setStatus(HttpStatus.TOO_MANY_REQUESTS.value());
        resposta.setHeader(HttpHeaders.RETRY_AFTER, String.valueOf(falta.plusMillis(999).toSeconds()));
        resposta.setContentType("application/problem+json;charset=UTF-8");
        resposta.getWriter().write("""
                {"status": 429, "detail": "Muitas tentativas. Espere %d min e tente de novo, ou fale com a equipe."}"""
                .formatted(minutos));
    }
}
