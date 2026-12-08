from services import View



class UI:
    @staticmethod
    def cadastrar_cliente():
        try:
            nome = input("Nome: ")
            email = input("E-mail: ")
            senha = input("Senha: ")
            View.cliente_inserir(nome, email, senha)
            print("Cliente cadastrado com sucesso!")
        except ValueError as erro:
            print(f"[Erro de Validação]: {erro}")
        except Exception as erro:
            print(f"[Erro Inesperado]: {erro}")

    @staticmethod
    def reajustar_produto():
        try:
            id_prod = int(input("ID do Produto: "))
            perc = float(input("Percentual de reajuste (%): "))
            View.produto_reajustar_preco(id_prod, perc)
            print("Preço reajustado com sucesso!")
        except ValueError as erro:
            print(f"[Erro]: {erro}")