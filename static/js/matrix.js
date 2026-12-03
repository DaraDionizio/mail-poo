const canvas = document.getElementById('matrix-bg');
const ctx = canvas.getContext('2d');

// Ajusta o tamanho do canvas para a tela inteira
function ajustarTela() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
ajustarTela();

// Caracteres legíveis (letras, números e símbolos de código)
const caracteres = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*<>/{}[]';
const tamanhoFonte = 15;
let colunas = Math.floor(canvas.width / tamanhoFonte);
let gotas = Array(colunas).fill(1);

// Cores da sua paleta
const coresPaleta = ['#4F905F', '#6C9D5C', '#5C9D8C'];

function desenharMatrix() {
    // Cria o rastro suave de desvanecimento
    ctx.fillStyle = 'rgba(7, 11, 9, 0.08)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.font = `${tamanhoFonte}px "JetBrains Mono", monospace`;

    for (let i = 0; i < gotas.length; i++) {
        const texto = caracteres.charAt(Math.floor(Math.random() * caracteres.length));
        
        // Escolhe aleatoriamente um dos tons da sua paleta para cada caractere
        ctx.fillStyle = coresPaleta[Math.floor(Math.random() * coresPaleta.length)];
        
        ctx.fillText(texto, i * tamanhoFonte, gotas[i] * tamanhoFonte);

        // Reinicia a gota no topo de forma aleatória após cruzar a tela
        if (gotas[i] * tamanhoFonte > canvas.height && Math.random() > 0.975) {
            gotas[i] = 0;
        }

        gotas[i]++;
    }
}

// Controla a velocidade da queda (~22 FPS para ficar suave e não distrair)
setInterval(desenharMatrix, 45);

// Recalcula colunas se redimensionar a janela
window.addEventListener('resize', () => {
    ajustarTela();
    colunas = Math.floor(canvas.width / tamanhoFonte);
    gotas = Array(colunas).fill(1);
});