import smtplib
from threading import Lock
from fastapi import FastAPI, HTTPException
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse



from services import (
    ServicoEmail,
    ServicoAutenticacao
)

from schemas import (
    UsuarioCadastro,
    UsuarioConfirmacao,
    UsuarioReenvio,
    UsuarioResposta,
    MensagemResposta
)


app = FastAPI(
    title="Senac Auth",
    description="API de cadastro e verificação de e-mail",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


# Instanciando os serviços

servico_email = ServicoEmail(
    host="localhost",
    porta=1025,
    remetente="sistema@senac.example"
)

autenticacao = ServicoAutenticacao(servico_email)

lock = Lock()


@app.get("/", include_in_schema=False)
def inicio():

    return FileResponse(
        BASE_DIR / "static" / "index.html"
    )

@app.get("/nova-senha")
def ler_nova_senha():
    return FileResponse("static/nova-senha.html")

@app.get("/health")
def health():

    return {
        "status": "online"
    }


@app.get("/health/smtp")
def health_smtp():

    if not servico_email.verificar_conexao():

        raise HTTPException(
            status_code=503,
            detail="Servidor SMTP indisponível."
        )

    return {
        "status": "online",
        "servico": "SMTP"
    }


@app.post(
    "/usuarios",
    status_code=201,
    response_model=UsuarioResposta
)
def cadastrar_usuario(dados: UsuarioCadastro):

    try:

        with lock:

            usuario = autenticacao.cadastrar(
                nome=dados.nome,
                email=dados.email
            )

            return UsuarioResposta.model_validate(usuario)

    except ValueError as erro:

        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )

    except (smtplib.SMTPException, OSError):

        raise HTTPException(
            status_code=503,
            detail="Falha no envio do e-mail."
        )


@app.get(
    "/usuarios",
    response_model=list[UsuarioResposta]
)
def listar_usuarios():

    with lock:

        return [
            UsuarioResposta.model_validate(usuario)
            for usuario in autenticacao.listar_usuarios()
        ]


@app.post(
    "/usuarios/confirmar",
    response_model=MensagemResposta
)
def confirmar_email(dados: UsuarioConfirmacao):

    try:

        with lock:

            confirmado = autenticacao.confirmar_email(
                email=dados.email,
                codigo=dados.codigo
            )

        if not confirmado:

            raise HTTPException(
                status_code=400,
                detail="Código inválido ou expirado."
            )

        return {
            "mensagem": "E-mail confirmado com sucesso."
        }

    except ValueError as erro:

        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )


@app.post(
    "/usuarios/reenviar-codigo",
    response_model=MensagemResposta
)
def reenviar_codigo(dados: UsuarioReenvio):

    try:

        with lock:

            autenticacao.reenviar_codigo(dados.email)

        return {
            "mensagem": "Novo código enviado com sucesso."
        }

    except ValueError as erro:

        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )

    except (smtplib.SMTPException, OSError):

        raise HTTPException(
            status_code=503,
            detail="Falha no envio do e-mail."
        )

