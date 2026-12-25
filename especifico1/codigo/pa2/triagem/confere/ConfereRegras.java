/** Confere o Passo 3. Rode: bash rodar.sh ConfereRegras */
public class ConfereRegras {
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
        conferir("sala inteira", "alta", Regras.classificar(true, false));
        conferir("sala inteira e impede", "alta", Regras.classificar(true, true));
        conferir("impede alguém", "média", Regras.classificar(false, true));
        conferir("nem um nem outro", "baixa", Regras.classificar(false, false));
        conferir("prazo da alta", 2, Regras.prazo("alta"));
        conferir("prazo da média", 24, Regras.prazo("média"));
        conferir("prazo da baixa", 120, Regras.prazo("baixa"));
        conferir("média com 24 horas não atrasou", false, Regras.atrasado("média", 24));
        conferir("média com 25 horas atrasou", true, Regras.atrasado("média", 25));
        System.out.println(certos + " de " + total + " certos");
    }
}
