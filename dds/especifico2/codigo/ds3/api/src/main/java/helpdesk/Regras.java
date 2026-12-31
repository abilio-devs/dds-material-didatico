package helpdesk;

/** As regras de triagem do help desk. */
public class Regras {
    static String classificar(boolean salaInteira, boolean impede) {
        if (salaInteira) {
            return "alta";
        }
        if (impede) {
            return "média";
        }
        return "baixa";
    }

    static int prazo(String prioridade) {
        return switch (prioridade) {
            case "alta" -> 2;
            case "média" -> 24;
            case "baixa" -> 120;
            default -> throw new IllegalArgumentException("prioridade desconhecida: " + prioridade);
        };
    }

    static boolean atrasado(String prioridade, int horas) {
        return horas > prazo(prioridade);
    }
}
