
function init() {
    const horaAtual = new Date().getHours();
    
    const saudacaoHeading = document.getElementById('heading-saudacao');

    let saudacao;
    if (horaAtual >= 6 && horaAtual < 12) {
        saudacao = "Bom dia!";
    } else if (horaAtual >= 12 && horaAtual < 20) {
        saudacao = "Boa tarde!";
    } else {
        saudacao = "Boa noite!";
    }
    
    saudacaoHeading.textContent = saudacao;
}
