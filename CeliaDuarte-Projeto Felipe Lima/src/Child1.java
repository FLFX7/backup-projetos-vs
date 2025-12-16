// Child1.java

public class Child1 extends Parent1 { // Herança de Parent1

    // Atributo adicional
    private String schoolName; // Encapsulamento

    // Construtor
    public Child1(String name, int age, String schoolName) {
        super(name, age); // Herança: usa o construtor da classe base (Parent1).
        this.schoolName = schoolName; // Abstração: esconde a lógica de atribuição interna.
    }

    // Método getter e setter para o novo atributo
    public String getSchoolName() { // Encapsulamento
        return schoolName;
    }

    public void setSchoolName(String schoolName) { // Encapsulamento
        this.schoolName = schoolName;
    }

    // Sobrescreve o método displayInfo da classe pai (polimorfismo)
    @Override
    public void displayInfo() {
        super.displayInfo(); // Chama o método da classe pai
        System.out.println("School: " + schoolName); // Adiciona a informação adicional
    }
}
