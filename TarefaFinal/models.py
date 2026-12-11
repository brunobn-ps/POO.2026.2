from datetime import datetime


class Cliente:
    def __init__(self, id: int, nome: str, email: str, senha: str):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_senha(senha)

    def get_id(self): return self.__id
    def set_id(self, id: int):
        if id < 0: raise ValueError("ID não pode ser negativo.")
        self.__id = id

    def get_nome(self): return self.__nome
    def set_nome(self, nome: str):
        if not nome or not nome.strip():
            raise ValueError("Nome do cliente não pode ser vazio.")
        self.__nome = nome.strip()

    def get_email(self): return self.__email
    def set_email(self, email: str):
        if not email or not email.strip() or "@" not in email:
            raise ValueError("E-mail inválido ou vazio.")
        self.__email = email.strip().lower()

    def get_senha(self): return self.__senha
    def set_senha(self, senha: str):
        if not senha or not senha.strip():
            raise ValueError("Senha não pode ser vazia.")
        self.__senha = senha

    def __str__(self):
        return f"{self.__id} - {self.__nome} ({self.__email})"


class Categoria:
    def __init__(self, id: int, descricao: str):
        self.set_id(id)
        self.set_descricao(descricao)

    def get_id(self): return self.__id
    def set_id(self, id: int):
        if id < 0: raise ValueError("ID não pode ser negativo.")
        self.__id = id

    def get_descricao(self): return self.__descricao
    def set_descricao(self, descricao: str):
        if not descricao or not descricao.strip():
            raise ValueError("Descrição da categoria não pode ser vazia.")
        self.__descricao = descricao.strip()

    def __str__(self):
        return f"{self.__id} - {self.__descricao}"


class Produto:
    def __init__(self, id: int, descricao: str, preco: float, estoque: int, id_categoria: int, imagem: str = ""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_imagem(imagem)

    def get_id(self): return self.__id
    def set_id(self, id: int):
        if id < 0: raise ValueError("ID inválido.")
        self.__id = id

    def get_descricao(self): return self.__descricao
    def set_descricao(self, descricao: str):
        if not descricao or not descricao.strip():
            raise ValueError("Descrição do produto não pode ser vazia.")
        self.__descricao = descricao.strip()

    def get_preco(self): return self.__preco
    def set_preco(self, preco: float):
        if preco <= 0:
            raise ValueError("O preço do produto deve ser maior que zero.")
        self.__preco = float(preco)

    def get_estoque(self): return self.__estoque
    def set_estoque(self, estoque: int):
        if estoque < 0:
            raise ValueError("O estoque do produto não pode ser negativo.")
        self.__estoque = int(estoque)

    def get_id_categoria(self): return self.__id_categoria
    def set_id_categoria(self, id_categoria: int):
        self.__id_categoria = id_categoria

    def get_imagem(self): return self.__imagem
    def set_imagem(self, imagem: str):
        self.__imagem = imagem.strip() if imagem else ""

    def __str__(self):
        return f"{self.__id} - {self.__descricao} (R$ {self.__preco:.2f} | Estoque: {self.__estoque})"


class Entregador:
    def __init__(self, id: int, nome: str, email: str, fone: str, veiculo: str, senha: str):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_veiculo(veiculo)
        self.set_senha(senha)

    def get_id(self): return self.__id
    def set_id(self, id: int):
        if id < 0: raise ValueError("ID não pode ser negativo.")
        self.__id = id

    def get_nome(self): return self.__nome
    def set_nome(self, nome: str):
        if not nome or not nome.strip():
            raise ValueError("Nome do entregador não pode ser vazio.")
        self.__nome = nome.strip()

    def get_email(self): return self.__email
    def set_email(self, email: str):
        if not email or not email.strip() or "@" not in email:
            raise ValueError("E-mail inválido ou vazio.")
        self.__email = email.strip().lower()

    def get_fone(self): return self.__fone
    def set_fone(self, fone: str):
        if not fone or not fone.strip():
            raise ValueError("Telefone não pode ser vazio.")
        self.__fone = fone.strip()

    def get_veiculo(self): return self.__veiculo
    def set_veiculo(self, veiculo: str):
        if not veiculo or not veiculo.strip():
            raise ValueError("Veículo não pode ser vazio.")
        self.__veiculo = veiculo.strip()

    def get_senha(self): return self.__senha
    def set_senha(self, senha: str):
        if not senha or not senha.strip():
            raise ValueError("Senha não pode ser vazia.")
        self.__senha = senha

    def __str__(self):
        return f"{self.__id} - {self.__nome} ({self.__veiculo})"


class Venda:
    STATUS_VALIDOS = ["Carrinho", "Pedido realizado", "Pedido enviado", "Pedido entregue"]

    def __init__(self, id: int, data: datetime, carrinho: bool, total: float, id_cliente: int,
                 id_entregador: int = 0, status: str = "Carrinho"):
        self.set_id(id)
        self.set_data(data)
        self.__carrinho = carrinho
        self.set_total(total)
        self.__id_cliente = id_cliente
        self.set_id_entregador(id_entregador)
        self.set_status(status)

    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id

    def get_data(self): return self.__data
    def set_data(self, data: datetime):
        if data > datetime.now():
            raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = data

    def is_carrinho(self): return self.__carrinho
    def set_carrinho(self, carrinho: bool): self.__carrinho = carrinho

    def get_total(self): return self.__total
    def set_total(self, total: float):
        if total < 0:
            raise ValueError("O total da venda não pode ser negativo.")
        self.__total = float(total)

    def get_id_cliente(self): return self.__id_cliente

    def get_id_entregador(self): return self.__id_entregador
    def set_id_entregador(self, id_entregador: int):
        if id_entregador < 0:
            raise ValueError("ID de entregador inválido.")
        self.__id_entregador = int(id_entregador)

    def get_status(self): return self.__status
    def set_status(self, status: str):
        if status not in self.STATUS_VALIDOS:
            raise ValueError(f"Status inválido. Use: {self.STATUS_VALIDOS}")
        self.__status = status

    def __str__(self):
        return f"Pedido #{self.__id} | Data: {self.__data.strftime('%d/%m/%Y %H:%M')} | Total: R$ {self.__total:.2f} | Status: {self.__status}"


class VendaItem:
    def __init__(self, id: int, qtd: int, preco: float, id_venda: int, id_produto: int):
        self.set_id(id)
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.__id_venda = id_venda
        self.__id_produto = id_produto

    def get_id(self): return self.__id
    def set_id(self, id: int): self.__id = id

    def get_qtd(self): return self.__qtd
    def set_qtd(self, qtd: int):
        if qtd <= 0:
            raise ValueError("A quantidade do item deve ser maior que zero.")
        self.__qtd = int(qtd)

    def get_preco(self): return self.__preco
    def set_preco(self, preco: float):
        if preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def get_id_venda(self): return self.__id_venda
    def get_id_produto(self): return self.__id_produto