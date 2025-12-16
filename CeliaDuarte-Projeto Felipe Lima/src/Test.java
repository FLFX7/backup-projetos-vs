// Test.java

public class Test {
    public static void main(String[] args) {
        // Criando um objeto da classe Parent1
        Parent1 parent = new Parent1("Felipe Lima", 31);
        parent.displayInfo(); // Polimorfismo: o método chamado depende do tipo do objeto.

        System.out.println(); // Separador

        // Criando um objeto da classe Child1
        Child1 child = new Child1("Neusa Belarmino", 56, "Luzza FP");
        child.displayInfo(); // Polimorfismo: chama o método sobrescrito em Child1.
    }
}

