import java.util.ArrayList;
import java.util.List;

/** Confere o exercício 7. Crie Entregador, APe, DeBicicleta, DeMoto e Central. */
public class ConfereEntrega {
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

    /** Certo se a ação for recusada com uma exceção. */
    static void recusa(String caso, Runnable acao) {
        total++;
        try {
            acao.run();
            System.out.println("ERRADO  " + caso + ": devia ser recusado");
        } catch (IllegalArgumentException | IllegalStateException erro) {
            certos++;
            System.out.println("certo   " + caso);
        }
    }

    public static void main(String[] args) {
        conferir("a pé, 1000 m", 13, new APe().minutos(1000));
        conferir("bicicleta, 1000 m", 4, new DeBicicleta().minutos(1000));
        conferir("moto, 1000 m", 7, new DeMoto().minutos(1000));
        ArrayList<Entregador> todos = new ArrayList<>(List.of(new APe(), new DeBicicleta(), new DeMoto()));
        conferir("perto, ganha a bicicleta", "bicicleta", Central.maisRapido(todos, 1000).nome());
        conferir("longe, ganha a moto", "moto", Central.maisRapido(todos, 5000).nome());
        todos.add(new Entregador() {
            @Override
            public String nome() {
                return "drone";
            }

            @Override
            public int minutos(int metros) {
                return 1;
            }
        });
        conferir("um tipo que a Central não conhece", "drone", Central.maisRapido(todos, 5000).nome());
        System.out.println(certos + " de " + total + " certos");
    }
}
