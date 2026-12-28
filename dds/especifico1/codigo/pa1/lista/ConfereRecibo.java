/** Confere o exercício 16. Crie a classe Recibo. */
public class ConfereRecibo {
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
        conferir("total de 3 pastéis", 2100, Recibo.total(3, 700));
        conferir("total de nada", 0, Recibo.total(0, 700));
        conferir("linha", "3 x pastel = R$ 21,00", Recibo.linha("pastel", 3, 700));
        conferir("centavos", "2 x bala = R$ 0,50", Recibo.linha("bala", 2, 25));
        System.out.println(certos + " de " + total + " certos");
    }
}
