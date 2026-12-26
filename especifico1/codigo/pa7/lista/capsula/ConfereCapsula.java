import java.nio.file.Path;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.time.LocalDate;
import java.util.List;

/** Confere a classe Capsula. Apaga as cartas que estiverem no esquema capsula. */
public class ConfereCapsula {
    public static void main(String[] args) throws Exception {
        Banco banco = new Banco(Path.of("banco.properties"), "capsula");
        limpar(banco, "carta");
        Capsula capsula = new Capsula(banco);
        LocalDate dia = LocalDate.of(2037, 5, 20);
        conferir("cápsula vazia", List.of(), capsula.abertas(dia));
        capsula.guardar("Oi, futuro!", "Lia", dia);
        capsula.guardar("Quem será que escreveu?", null, dia.minusYears(5));
        conferir("um dia antes, só a mais antiga", List.of("sem nome: Quem será que escreveu?"), capsula.abertas(dia.minusDays(1)));
        conferir("no dia, as duas, por data", List.of("sem nome: Quem será que escreveu?", "Lia: Oi, futuro!"), capsula.abertas(dia));
        System.out.println(certos + " de " + total);
    }

    private static int certos = 0;
    private static int total = 0;

    private static void conferir(String caso, Object esperado, Object veio) {
        total++;
        if (esperado.equals(veio)) {
            certos++;
            System.out.println("certo  " + caso);
        } else {
            System.out.println("ERRADO " + caso + ": esperado " + esperado + ", veio " + veio);
        }
    }

    private static void limpar(Banco banco, String tabelas) throws SQLException {
        try (Connection conexao = banco.abrir();
             PreparedStatement comando = conexao.prepareStatement("TRUNCATE " + tabelas)) {
            comando.executeUpdate();
        }
    }
}
