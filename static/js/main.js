import { ServicoAutenticacao } from "./servicoAutenticacao.js";

// Instância do serviço e estado da aplicação.
const autenticacao = new ServicoAutenticacao();
let usuarioAtual = null;
let operacaoEmAndamento = false;

// Elementos da interface.
const telaCadastro = document.getElementById("tela-cadastro");
const telaVerificacao = document.getElementById("tela-verificacao");
const telaSucesso = document.getElementById("tela-sucesso");
const formCadastro = document.getElementById("form-cadastro");
const formVerificacao = document.getElementById("form-verificacao");
const campoNome = document.getElementById("nome");
const campoEmail = document.getElementById("email");
const campoCodigo = document.getElementById("codigo");
const emailDestinatario = document.getElementById("email-destinatario");
const mensagemSucesso = document.getElementById("mensagem-sucesso");
const feedback = document.getElementById("feedback");
const btnReenviar = document.getElementById("btn-reenviar");
const btnNovoCadastro = document.getElementById("btn-novo-cadastro");

function exibirTela(tela) {
    telaCadastro.hidden = true;
    telaVerificacao.hidden = true;
    telaSucesso.hidden = true;
    tela.hidden = false;
}

function exibirFeedback(mensagem, tipo = "") {
    feedback.textContent = mensagem;
    feedback.className = tipo;
}

function definirCarregamento(carregando) {
    operacaoEmAndamento = carregando;
    document.querySelectorAll("button").forEach((botao) => {
        botao.disabled = carregando;
    });
}

// Cadastro.
formCadastro.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    if (operacaoEmAndamento) return;
    const nome = campoNome.value.trim();
    const email = campoEmail.value.trim();
    definirCarregamento(true);
    exibirFeedback("Realizando cadastro...");
    try {
        usuarioAtual = await autenticacao.cadastrar(nome, email);
        emailDestinatario.textContent = usuarioAtual.email;
        exibirTela(telaVerificacao);
        exibirFeedback("Código enviado! Consulte o Mailpit.", "sucesso");
        campoCodigo.focus();
    } catch (erro) {
        exibirFeedback(erro.message, "erro");
    } finally {
        definirCarregamento(false);
    }
});

// Confirmação de e-mail.
formVerificacao.addEventListener("submit", async (evento) => {
    evento.preventDefault();
    if (operacaoEmAndamento || !usuarioAtual) return;
    const codigo = campoCodigo.value.trim();
    definirCarregamento(true);
    exibirFeedback("Verificando código...");
    try {
        await autenticacao.confirmarEmail(usuarioAtual.email, codigo);
        usuarioAtual.email_verificado = true;
        mensagemSucesso.textContent = `Olá, ${usuarioAtual.nome}! Seu cadastro foi verificado com sucesso.`;
        exibirTela(telaSucesso);
        exibirFeedback("");
    } catch (erro) {
        exibirFeedback(erro.message, "erro");
    } finally {
        definirCarregamento(false);
    }
});

// Reenvio do código.
btnReenviar.addEventListener("click", async () => {
    if (operacaoEmAndamento || !usuarioAtual) return;
    definirCarregamento(true);
    exibirFeedback("Solicitando novo código...");
    try {
        const resposta = await autenticacao.reenviarCodigo(usuarioAtual.email);
        campoCodigo.value = "";
        exibirFeedback(resposta.mensagem, "sucesso");
    } catch (erro) {
        exibirFeedback(erro.message, "erro");
    } finally {
        definirCarregamento(false);
    }
});

// Reinicia a interface para um novo cadastro.
btnNovoCadastro.addEventListener("click", () => {
    usuarioAtual = null;
    formCadastro.reset();
    formVerificacao.reset();
    exibirFeedback("");
    exibirTela(telaCadastro);
    campoNome.focus();
});
