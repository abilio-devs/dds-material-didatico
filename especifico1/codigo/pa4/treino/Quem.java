/** Treino: quem responde? Escreva as quatro linhas antes de rodar. */
public class Quem {
    static class Instrumento {
        String som() {
            return "...";
        }

        String apresentar() {
            return "Eu faço " + som();
        }
    }

    static class Tambor extends Instrumento {
        @Override
        String som() {
            return "tum";
        }
    }

    static class Flauta extends Instrumento {
        @Override
        String som() {
            return "fiu";
        }

        @Override
        String apresentar() {
            return super.apresentar() + ", bem baixinho";
        }
    }

    public static void main(String[] args) {
        Instrumento[] banda = {new Instrumento(), new Tambor(), new Flauta()};
        for (Instrumento instrumento : banda) {
            System.out.println(instrumento.apresentar());
        }
        Instrumento ultimo = banda[1];
        System.out.println(ultimo.som());
    }
}
