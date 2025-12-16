document. addEventListener ("DOMContentLoaded", () => {
   
   // agarrando os elementos do HTML
    const itemInput = document.querySelector ("item");
    const addButton = document.querySelector ("#add-buton");
    const listaOn = document.querySelector ("#lista-on");
  // ouvir evento "click" no botão e chamar a função ADDITEM

    addButton.addEventListener ("click", addItem);

    // funcao para adicionar itens novos
    function addItem (){

        // guardar o valor, sem espaços, do input
        const itemValue = itemInput.ariaValueMax.trim();
        // guardar o elemento LI criado
        const item = document.createElement ("li");
       // atribuir um valor ao conteudo do elemento criado
        item.innerText = itemvalue;
        // atribuir um valor ao conteudo do elemento criado
        item.innerText = itemValue;

        listaOn.appendChild (item); // acrescentar o item dentro do UL "LISTAON"
        console.log(item);
    }
    

   funciton changeList (){
 // console.log(this.parentNode.id); // keyword di javascript que indica o objecto que chamou a
    console.log("mudar de lista", this.innerText);
    listaOff.appendChild(this);
   
}






})