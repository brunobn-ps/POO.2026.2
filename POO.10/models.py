# CAMADA DE MODELO / DADOS

import json
import os
from datetime import datetime


class Cliente:
    def __init__(self, id: int, nome: str, email: str, fone: str, senha: str):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        self.senha = senha

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(d):
        return Cliente(d["id"], d["nome"], d["email"], d["fone"], d["senha"])


# ============================================================

class Categoria:
    def __init__(self, id: int, descricao: str):
        self.id = id
        self.descricao = descricao
    
    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(d):
        return Categoria(d["id"], d["descricao"])


# ============================================================

class Produto:
    def __init__(self, id: int, descricao: str, preco: float, estoque: int, id_categoria: int):
        self.id = id
        self.descricao = descricao
        self.preco = preco
        self.estoque = estoque
        self.id_categoria = id_categoria

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(d):
        return Produto(d["id"], d["descricao"], d["preco"], d["estoque"], d["id_categoria"])


# ============================================================

class VendaItem:
    def __init__(self, id_produto: int, descricao: str, qtd: int, preco: float):
        self.id_produto = id_produto
        self.descricao = descricao
        self.qtd = qtd
        self.preco = preco

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(d):
        return VendaItem(d["id_produto"], d["descricao"], d["qtd"], d["preco"])


# ============================================================

class Venda:
    def __init__(self, id: int, data: str, carrinho: bool, total: float, id_cliente: int, itens: list = None):
        self.id = id
        self.data = data
        self.carrinho = carrinho 
        self.total = total
        self.id_cliente = id_cliente
        self.itens = itens if itens is not None else []

    def to_dict(self):
        return {
            "id": self.id,
            "data": self.data,
            "carrinho": self.carrinho,
            "total": self.total,
            "id_cliente": self.id_cliente,
            "itens": [i.to_dict() for i in self.itens]
        }

    @staticmethod
    def from_dict(d):
        itens = [VendaItem.from_dict(i) for i in d.get("itens", [])]
        return Venda(d["id"], d["data"], d["carrinho"], d["total"], d["id_cliente"], itens)


# ============================================================

class Persistencia:
    @staticmethod
    def carregar(arquivo: str, cls):
        if not os.path.exists(arquivo):
            return []
        with open(arquivo, "r", encoding="utf-8") as f:
            try:
                dados = json.load(f)
                return [cls.from_dict(item) for item in dados]
            except json.JSONDecodeError:
                return []
    @staticmethod
    def salvar(arquivo: str, lista_objetos: list):
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump([obj.to_dict() for obj in lista_objetos], f, indent=4, ensure_ascii=False)