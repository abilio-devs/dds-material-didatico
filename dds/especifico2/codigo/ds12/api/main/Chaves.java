package helpdesk;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.security.SecureRandom;
import java.util.Base64;
import java.util.HexFormat;

/** Sorteia chaves de aparelho e calcula o resumo, que é o que vai para o banco. */
public class Chaves {
    /** 32 bytes sorteados: ninguém adivinha, nem tentando por séculos. O começo diz de onde a chave é. */
    static String sortear() {
        byte[] sorteio = new byte[32];
        new SecureRandom().nextBytes(sorteio);
        return "hd_" + Base64.getUrlEncoder().withoutPadding().encodeToString(sorteio);
    }

    static String resumir(String chave) {
        try {
            byte[] resumo = MessageDigest.getInstance("SHA-256").digest(chave.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(resumo);
        } catch (NoSuchAlgorithmException erro) {
            throw new IllegalStateException("todo Java tem SHA-256", erro);
        }
    }

    public static void main(String[] args) {
        String nome = IO.readln("Nome do aparelho, como Sensor do Lab 2: ");
        String sala = IO.readln("Sala: ");
        if (nome == null || sala == null || (nome + sala).contains("'") || nome.isBlank() || sala.isBlank()) {
            IO.println("Escreva o nome e a sala, sem apóstrofo.");
            return;
        }
        String chave = sortear();
        IO.println("Chave (vai para o .env do aparelho, e não aparece de novo): " + chave);
        IO.println("INSERT INTO v2.aparelho (nome, sala, chave) VALUES ('%s', '%s', '%s');"
                .formatted(nome, sala, resumir(chave)));
    }
}
