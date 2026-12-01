import time

from models import Usuario, CodigoVerificacao
from services.servico_email import ServicoEmail


class ServicoAutenticacao:

    def __init__(self, servico_email: ServicoEmail):

        self.servico_email = servico_email
        self.usuarios = {}
        self.codigos = {}
        self.ultimos_envios = {}

    def cadastrar(self, nome: str, email: str) -> Usuario:

        email = email.strip().lower()
        nome = nome.strip()

        if not nome or not email:
            raise ValueError("Nome e e-mail são obrigatórios.")

        if email in self.usuarios:
            raise ValueError("Este e-mail já está cadastrado.")

        # Instancia um novo usuário
        usuario = Usuario(nome, email)

        # Instancia um código de verificação
        verificacao = CodigoVerificacao()

        # Envia o código antes de concluir o cadastro
        self.enviar_codigo(usuario, verificacao)

        # Armazena os objetos nos dicionários
        self.usuarios[email] = usuario
        self.codigos[email] = verificacao
        self.ultimos_envios[email] = time.monotonic()

        return usuario

    def buscar_usuario(self, email: str) -> Usuario:

        email = email.strip().lower()

        usuario = self.usuarios.get(email)

        if usuario is None:
            raise ValueError("Usuário não encontrado.")

        return usuario

    def enviar_codigo(
        self,
        usuario: Usuario,
        verificacao: CodigoVerificacao
    ):

        assunto = "Senac Auth - Confirmação de e-mail"

        conteudo = (
            f"Olá, {usuario.nome}!\n\n"
            f"Seu código de verificação é: "
            f"{verificacao.codigo}\n\n"
            "Este código é válido por 5 minutos.\n\n"
            "Equipe Senac Auth"
        )

        self.servico_email.enviar(
            destinatario=usuario.email,
            assunto=assunto,
            conteudo=conteudo
        )

    def confirmar_email(
        self,
        email: str,
        codigo: str
    ) -> bool:

        usuario = self.buscar_usuario(email)

        if usuario.email_verificado:
            raise ValueError("E-mail já verificado.")

        verificacao = self.codigos.get(usuario.email)

        if verificacao is None:
            raise ValueError("Código não encontrado.")

        if not verificacao.validar(codigo):
            return False

        usuario.confirmar_email()

        del self.codigos[usuario.email]

        return True

    def reenviar_codigo(self, email: str):

        usuario = self.buscar_usuario(email)

        if usuario.email_verificado:
            raise ValueError("E-mail já verificado.")

        ultimo_envio = self.ultimos_envios[usuario.email]

        if time.monotonic() - ultimo_envio < 60:
            raise ValueError(
                "Aguarde 60 segundos antes de reenviar."
            )

        verificacao = CodigoVerificacao()

        self.enviar_codigo(usuario, verificacao)

        # Substitui o código anterior
        self.codigos[usuario.email] = verificacao

        self.ultimos_envios[usuario.email] = time.monotonic()

    def listar_usuarios(self) -> list[Usuario]:
        return list(self.usuarios.values())