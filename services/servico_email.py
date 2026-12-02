import smtplib
from email.message import EmailMessage


class ServicoEmail:

    def __init__(self, host: str, porta: int, remetente: str):

        self.host = host
        self.porta = porta
        self.remetente = remetente

    def enviar(
        self,
        destinatario: str,
        assunto: str,
        conteudo: str
    ) -> None:

        # Cria um objeto que representa o e-mail
        mensagem = EmailMessage()

        # Define os cabeçalhos da mensagem
        mensagem["From"] = self.remetente
        mensagem["To"] = destinatario
        mensagem["Subject"] = assunto

        # Define o conteúdo da mensagem
        mensagem.set_content(conteudo)

        # Estabelece uma conexão com o servidor SMTP
        with smtplib.SMTP(
            self.host,
            self.porta,
            timeout=10
        ) as servidor:

            servidor.send_message(mensagem)

    def verificar_conexao(self) -> bool:
        try:

            with smtplib.SMTP(
                self.host,
                self.porta,
                timeout=5
            ) as servidor:

                codigo, resposta = servidor.noop()

                return codigo == 250

        except (smtplib.SMTPException, OSError):

            return False


