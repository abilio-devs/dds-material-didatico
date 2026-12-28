import java.time.LocalDateTime;
import java.util.LinkedHashMap;
import java.util.Map;

/** Recebe o alerta de um sensor e decide se ele vira um chamado novo. Copie para a pasta src do HelpDesk. */
public class Alertas {
    private static final String INICIO = "Alerta do sensor: ";

    private final HelpDesk desk;

    public Alertas(HelpDesk desk) {
        this.desk = desk;
    }

    /** O chamado em aberto que um sensor já abriu para essa sala, ou null. O de uma pessoa não conta. */
    public Chamado jaAberto(String sala) {
        return null;
    }

    /** Pronto: abre o chamado, com a prioridade de quem afeta a sala inteira. */
    public Chamado abrir(String sala, String valor, LocalDateTime agora) {
        return desk.abrir(sala, INICIO + valor, Regras.classificar(true, false), agora);
    }

    /** Pronto: confere os dados que o sensor mandou. */
    static Map<String, String> conferir(Map<String, String> dados) {
        Map<String, String> erros = new LinkedHashMap<>();
        String sala = dados.getOrDefault("sala", "").trim();
        String valor = dados.getOrDefault("valor", "").trim();
        if (sala.isEmpty() || sala.length() > 40) {
            erros.put("sala", "Diga a sala do sensor");
        }
        if (valor.isEmpty() || valor.length() > 100) {
            erros.put("valor", "Diga o que o sensor mediu");
        }
        return erros;
    }
}
