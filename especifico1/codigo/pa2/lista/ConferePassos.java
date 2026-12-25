import java.util.ArrayList;
import java.util.List;

/** Confere o exercício 7. Crie a classe Passos. */
public class ConferePassos {
    static int certos = 0;
    static int total = 0;

    static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo   " + caso);
        } else {
            System.out.println("ERRADO  " + caso + ": esperava <" + esperado + ">, veio <" + veio + ">");
        }
    }

    public static void main(String[] args) {
        ArrayList<Integer> semana = new ArrayList<>(List.of(4200, 8000, 7999, 12350, 0, 8001, 3000));
        conferir("total da semana", 43550, Passos.total(semana));
        conferir("maior dia", 12350, Passos.maior(semana));
        conferir("dias na meta de 8000", 3, Passos.diasNaMeta(semana, 8000));
        conferir("média, sem a parte quebrada", 6221, Passos.media(semana));
        conferir("média de lista vazia", 0, Passos.media(new ArrayList<>()));
        System.out.println(certos + " de " + total + " certos");
    }
}
