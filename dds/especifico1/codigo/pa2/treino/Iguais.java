/** Passo 4: o texto digitado é igual a "alta"? */
public class Iguais {
    public static void main(String[] args) {
        String lida = IO.readln("Digite alta: ");
        System.out.println(lida == "alta");
        System.out.println(lida.equals("alta"));
    }
}
