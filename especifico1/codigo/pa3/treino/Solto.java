/** Passo 1: um chamado com os dados soltos. Compila, roda e não protege nada. */
public class Solto {
    int numero;
    String sala;
    String prioridade;

    public static void main(String[] args) {
        Solto chamado = new Solto();
        chamado.numero = 41;
        chamado.sala = "Lab 2";
        chamado.prioridade = "urgentíssima";
        System.out.println("#" + chamado.numero + " | " + chamado.sala + " | " + chamado.prioridade);

        Solto outro = chamado;
        outro.sala = "Biblioteca";
        System.out.println(chamado.sala);

        Solto vazio = new Solto();
        System.out.println(vazio.numero + " " + vazio.sala);
    }
}
