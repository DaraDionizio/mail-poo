import secrets
import time


class CodigoVerificacao:

    def __init__(self):

        self.codigo = f"{secrets.randbelow(1000000):06d}"
        self.expiracao = time.monotonic() + 300
        self.utilizado = False
        self.tentativas = 0

    def expirou(self) -> bool:

        return time.monotonic() >= self.expiracao

    def validar(self, codigo_informado: str) -> bool:

        if self.utilizado:
            return False

        if self.expirou():
            return False

        if self.tentativas >= 5:
            return False

        self.tentativas += 1

        if not secrets.compare_digest(
            self.codigo,
            codigo_informado
        ):
            return False

        self.utilizado = True

        return True

