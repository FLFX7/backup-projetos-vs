// Parent1.java

public class Parent1 {
    // Atributos privados (encapsulamento)
    private String name;
    private int age;

    // Construtor
    public Parent1(String name, int age) {
        this.name = name; // Abstração: esconde a lógica de atribuição interna. 
        this.age = age;
    }

    // Métodos getters e setters (encapsulamento)
    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }

    // Método para exibir informações (abstração)
    public void displayInfo() {
        System.out.println("Name: " + name + ", Age: " + age);
    }
}
