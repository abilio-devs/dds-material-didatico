package brinquedoteca;

public class JaEmprestado extends RuntimeException {
    public JaEmprestado(String brinquedo) {
        super(brinquedo + " já está emprestado.");
    }
}
