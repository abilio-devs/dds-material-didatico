/** Confere o exercício 6. Crie a classe Etiqueta. */
public class ConfereEtiqueta {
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
        conferir("computador", "PC-0012 [computador] Lab 2", Etiqueta.montar(12, "computador", "Lab 2"));
        conferir("projetor", "PC-0340 [projetor] sala 105", Etiqueta.montar(340, "projetor", "sala 105"));
        conferir("um dígito", "PC-0007 [teclado] Biblioteca", Etiqueta.montar(7, "teclado", "Biblioteca"));
        conferir("quatro dígitos", "PC-1500 [mouse] Lab 1", Etiqueta.montar(1500, "mouse", "Lab 1"));
        System.out.println(certos + " de " + total + " certos");
    }
}
