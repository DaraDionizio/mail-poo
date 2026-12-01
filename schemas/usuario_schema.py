from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UsuarioCadastro(BaseModel):

    nome: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr


class UsuarioConfirmacao(BaseModel):

    email: EmailStr

    codigo: str = Field(
        pattern=r"^[0-9]{6}$"
    )


class UsuarioReenvio(BaseModel):

    email: EmailStr


class UsuarioResposta(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    nome: str
    email: EmailStr
    email_verificado: bool


class MensagemResposta(BaseModel):

    mensagem: str

