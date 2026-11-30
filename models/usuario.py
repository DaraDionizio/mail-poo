class Usuario:

    def __init__(self, nome: str, email: str):

        self.nome = nome
        self.email = email
        self.email_verificado = False

    def confirmar_email(self):

        self.email_verificado = True

    def exibir_informacoes(self):

        print(f"Nome: {self.nome}")
        print(f"E-mail: {self.email}")

        if self.email_verificado:
            print("Situação: E-mail verificado")
        else:
            print("Situação: E-mail não verificado")

