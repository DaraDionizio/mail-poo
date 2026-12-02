export class ServicoAutenticacao {
    constructor(baseURL = "") {
        this.baseURL = baseURL;
    }

    async requisicao(endpoint, metodo, dados = null) {
        const configuracao = {
            method: metodo,
            headers: { "Content-Type": "application/json" }
        };
        if (dados !== null) {
            configuracao.body = JSON.stringify(dados);
        }
        const resposta = await fetch(this.baseURL + endpoint, configuracao);
        const resultado = await resposta.json();
        if (!resposta.ok) {
            const mensagem = typeof resultado.detail === "string"
                ? resultado.detail
                : "Verifique os dados informados.";
            throw new Error(mensagem);
        }
        return resultado;
    }

    async cadastrar(nome, email) {
        return await this.requisicao("/usuarios", "POST", { nome, email });
    }

    async confirmarEmail(email, codigo) {
        return await this.requisicao("/usuarios/confirmar", "POST", { email, codigo });
    }

    async reenviarCodigo(email) {
        return await this.requisicao("/usuarios/reenviar-codigo", "POST", { email });
    }

    async listarUsuarios() {
        return await this.requisicao("/usuarios", "GET");
    }
}
