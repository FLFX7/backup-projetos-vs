
let contadorCliques = 0;


const botao = document.getElementById("contadorBtn");


function atualizarTextoBotao() {
   
    contadorCliques++;

    
    botao.textContent = `Número de Cliques: ${contadorCliques} vezes`;
}


botao.addEventListener("click", atualizarTextoBotao);
