import json
from abc import ABC, abstractmethod
from datetime import datetime
from models import Cliente, Categoria, Produto, Entregador, Venda, VendaItem


class DAO(ABC):
    _objetos = []

    @classmethod
    def inserir(cls, obj):
        cls.abrir()
        id_novo = max((x.get_id() for x in cls._objetos), default=0) + 1
        obj.set_id(id_novo)
        cls._objetos.append(obj)
        cls.salvar()

    @classmethod
    def listar(cls) -> list:
        cls.abrir()
        return cls._objetos

    @classmethod
    def listar_id(cls, id: int):
        cls.abrir()
        for obj in cls._objetos:
            if obj.get_id() == id:
                return obj
        return None

    @classmethod
    def atualizar(cls, obj):
        atual = cls.listar_id(obj.get_id())
        if atual is not None:
            idx = cls._objetos.index(atual)
            cls._objetos[idx] = obj
            cls.salvar()

    @classmethod
    def excluir(cls, obj):
        atual = cls.listar_id(obj.get_id())
        if atual is not None:
            cls._objetos.remove(atual)
            cls.salvar()

    @classmethod
    @abstractmethod
    def abrir(cls):
        pass

    @classmethod
    @abstractmethod
    def salvar(cls):
        pass


class ClienteDAO(DAO):
    _objetos = []

    @classmethod
    def abrir(cls):
        cls._objetos = []
        try:
            with open("clientes.json", mode="r", encoding="utf-8") as f:
                dados = json.load(f)
                for d in dados:
                    cls._objetos.append(Cliente(d["id"], d["nome"], d["email"], d["senha"]))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("clientes.json", mode="w", encoding="utf-8") as f:
            dados = [{"id": c.get_id(), "nome": c.get_nome(), "email": c.get_email(), "senha": c.get_senha()} for c in cls._objetos]
            json.dump(dados, f, indent=4, ensure_ascii=False)


class EntregadorDAO(DAO):
    _objetos = []

    @classmethod
    def abrir(cls):
        cls._objetos = []
        try:
            with open("entregadores.json", mode="r", encoding="utf-8") as f:
                dados = json.load(f)
                for d in dados:
                    cls._objetos.append(Entregador(d["id"], d["nome"], d["email"], d["fone"], d["veiculo"], d["senha"]))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("entregadores.json", mode="w", encoding="utf-8") as f:
            dados = [{
                "id": e.get_id(),
                "nome": e.get_nome(),
                "email": e.get_email(),
                "fone": e.get_fone(),
                "veiculo": e.get_veiculo(),
                "senha": e.get_senha()
            } for e in cls._objetos]
            json.dump(dados, f, indent=4, ensure_ascii=False)


class CategoriaDAO(DAO):
    _objetos = []

    @classmethod
    def abrir(cls):
        cls._objetos = []
        try:
            with open("categorias.json", mode="r", encoding="utf-8") as f:
                dados = json.load(f)
                for d in dados:
                    cls._objetos.append(Categoria(d["id"], d["descricao"]))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("categorias.json", mode="w", encoding="utf-8") as f:
            dados = [{"id": c.get_id(), "descricao": c.get_descricao()} for c in cls._objetos]
            json.dump(dados, f, indent=4, ensure_ascii=False)


class ProdutoDAO(DAO):
    _objetos = []

    @classmethod
    def abrir(cls):
        cls._objetos = []
        try:
            with open("produtos.json", mode="r", encoding="utf-8") as f:
                dados = json.load(f)
                for d in dados:
                    cls._objetos.append(Produto(
                        d["id"], d["descricao"], d["preco"], d["estoque"],
                        d["id_categoria"], d.get("imagem", "")
                    ))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("produtos.json", mode="w", encoding="utf-8") as f:
            dados = [{
                "id": p.get_id(),
                "descricao": p.get_descricao(),
                "preco": p.get_preco(),
                "estoque": p.get_estoque(),
                "id_categoria": p.get_id_categoria(),
                "imagem": p.get_imagem()
            } for p in cls._objetos]
            json.dump(dados, f, indent=4, ensure_ascii=False)


class VendaDAO(DAO):
    _objetos = []

    @classmethod
    def abrir(cls):
        cls._objetos = []
        try:
            with open("vendas.json", mode="r", encoding="utf-8") as f:
                dados = json.load(f)
                for d in dados:
                    data_dt = datetime.fromisoformat(d["data"])
                    status_padrao = "Carrinho" if d["carrinho"] else "Pedido realizado"
                    cls._objetos.append(Venda(
                        d["id"], data_dt, d["carrinho"], d["total"], d["id_cliente"],
                        d.get("id_entregador", 0), d.get("status", status_padrao)
                    ))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendas.json", mode="w", encoding="utf-8") as f:
            dados = [{
                "id": v.get_id(),
                "data": v.get_data().isoformat(),
                "carrinho": v.is_carrinho(),
                "total": v.get_total(),
                "id_cliente": v.get_id_cliente(),
                "id_entregador": v.get_id_entregador(),
                "status": v.get_status()
            } for v in cls._objetos]
            json.dump(dados, f, indent=4, ensure_ascii=False)


class VendaItemDAO(DAO):
    _objetos = []

    @classmethod
    def abrir(cls):
        cls._objetos = []
        try:
            with open("vendaitens.json", mode="r", encoding="utf-8") as f:
                dados = json.load(f)
                for d in dados:
                    cls._objetos.append(VendaItem(d["id"], d["qtd"], d["preco"], d["id_venda"], d["id_produto"]))
        except FileNotFoundError:
            pass

    @classmethod
    def salvar(cls):
        with open("vendaitens.json", mode="w", encoding="utf-8") as f:
            dados = [{
                "id": i.get_id(),
                "qtd": i.get_qtd(),
                "preco": i.get_preco(),
                "id_venda": i.get_id_venda(),
                "id_produto": i.get_id_produto()
            } for i in cls._objetos]
            json.dump(dados, f, indent=4, ensure_ascii=False)