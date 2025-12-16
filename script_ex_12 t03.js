
function verificarParidade() {
    
    const numero = parseInt(document.getElementById("numero").value);

    if (isNaN(numero)) {
        alert("Por favor, insira um número válido.");
    } else if (numero % 2 === 0) {
        alert("O número é par!");
    } else {
        alert("O número é ímpar!");
    }
}


document.getElementById("verificarBtn").addEventListener("click", verificarParidade);