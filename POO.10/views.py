from datetime import datetime
from models import Cliente, Categoria, Produto, Venda, VendaItem, Persistencia

ARQ_CLIENTES = "clientes.json"
ARQ_CATEGORIAS = "categorias.json"
ARQ_PRODUTOS = "produtos.json"
ARQ_VENDAS = "vendas.json"


class View:
    @staticmethod
    def inicializar_admin():
        clientes = View.cliente_listar()
        if not any(c.email == "admin" for c in clientes):
            View.cliente_inserir("Administrador", "admin", "0000-0000", "admin")

    @staticmethod
    def cliente_autenticar(email: str, senha: str):
        for c in View.cliente_listar():
            if c.email == email and c.senha == senha:
                return c
        return None

    @staticmethod
    def cliente_listar():
        return Persistencia.carregar(ARQ_CLIENTES, Cliente)

    @staticmethod
    def cliente_inserir(nome: str, email: str, fone: str, senha: str):
        clientes = View.cliente_listar()
        if any(c.email == email for c in clientes):
            raise ValueError("Já existe um usuário cadastrado com este e-mail.")
        novo_id = max([c.id for c in clientes], default=0) + 1
        clientes.append(Cliente(novo_id, nome, email, fone, senha))
        Persistencia.salvar(ARQ_CLIENTES, clientes)

    @staticmethod
    def cliente_atualizar(id: int, nome: str, email: str, fone: str, senha: str):
        clientes = View.cliente_listar()
        for c in clientes:
            if c.id == id:
                c.nome, c.email, c.fone, c.senha = nome, email, fone, senha
                break
        Persistencia.salvar(ARQ_CLIENTES, clientes)

    @staticmethod
    def cliente_excluir(id: int):
        clientes = [c for c in View.cliente_listar() if c.id != id]
        Persistencia.salvar(ARQ_CLIENTES, clientes)


# ============================================================

    @staticmethod
    def categoria_listar():
        return Persistencia.carregar(ARQ_CATEGORIAS, Categoria)

    @staticmethod
    def categoria_inserir(descricao: str):
        cats = View.categoria_listar()
        novo_id = max([c.id for c in cats], default=0) + 1
        cats.append(Categoria(novo_id, descricao))
        Persistencia.salvar(ARQ_CATEGORIAS, cats)

    @staticmethod
    def categoria_atualizar(id: int, descricao: str):
        cats = View.categoria_listar()
        for c in cats:
            if c.id == id:
                c.descricao = descricao
                break
        Persistencia.salvar(ARQ_CATEGORIAS, cats)

    @staticmethod
    def categoria_excluir(id: int):
        cats = [c for c in View.categoria_listar() if c.id != id]
        Persistencia.salvar(ARQ_CATEGORIAS, cats)


# ============================================================

    @staticmethod
    def produto_listar():
        return Persistencia.carregar(ARQ_PRODUTOS, Produto)

    @staticmethod
    def produto_inserir(descricao: str, preco: float, estoque: int, id_categoria: int):
        prods = View.produto_listar()
        novo_id = max([p.id for p in prods], default=0) + 1
        prods.append(Produto(novo_id, descricao, preco, estoque, id_categoria))
        Persistencia.salvar(ARQ_PRODUTOS, prods)

    @staticmethod
    def produto_atualizar(id: int, descricao: str, preco: float, estoque: int, id_categoria: int):
        prods = View.produto_listar()
        for p in prods:
            if p.id == id:
                p.descricao, p.preco, p.estoque, p.id_categoria = descricao, preco, estoque, id_categoria
                break
        Persistencia.salvar(ARQ_PRODUTOS, prods)

    @staticmethod
    def produto_excluir(id: int):
        prods = [p for p in View.produto_listar() if p.id != id]
        Persistencia.salvar(ARQ_PRODUTOS, prods)

    @staticmethod
    def produto_reajustar_preco(percentual: float):
        prods = View.produto_listar()
        fator = 1 + (percentual / 100.0)
        for p in prods:
            p.preco = round(p.preco * fator, 2)
        Persistencia.salvar(ARQ_PRODUTOS, prods)


# ============================================================

    @staticmethod
    def venda_listar_todas():
        return Persistencia.carregar(ARQ_VENDAS, Venda)

    @staticmethod
    def obter_carrinho_cliente(id_cliente: int) -> Venda:
        vendas = View.venda_listar_todas()
        for v in vendas:
            if v.id_cliente == id_cliente and v.carrinho:
                return v
        novo_id = max([v.id for v in vendas], default=0) + 1
        novo_carrinho = Venda(novo_id, datetime.now().strftime("%d/%m/%Y %H:%M"), True, 0.0, id_cliente, [])
        vendas.append(novo_carrinho)
        Persistencia.salvar(ARQ_VENDAS, vendas)
        return novo_carrinho

    @staticmethod
    def inserir_produto_carrinho(id_cliente: int, id_produto: int, qtd: int):
        if qtd <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        prods = View.produto_listar()
        produto = next((p for p in prods if p.id == id_produto), None)
        if not produto:
            raise ValueError("Produto não encontrado.")

        vendas = View.venda_listar_todas()
        carrinho = next((v for v in vendas if v.id_cliente == id_cliente and v.carrinho), None)
        if not carrinho:
            carrinho = View.obter_carrinho_cliente(id_cliente)
            vendas = View.venda_listar_todas()
            carrinho = next(v for v in vendas if v.id == carrinho.id)

        item_existente = next((i for i in carrinho.itens if i.id_produto == id_produto), None)
        qtd_total_desejada = qtd + (item_existente.qtd if item_existente else 0)

        if qtd_total_desejada > produto.estoque:
            raise ValueError(f"Estoque insuficiente. Disponível: {produto.estoque} unidade(s).")

        if item_existente:
            item_existente.qtd += qtd
            item_existente.preco = produto.preco
        else:
            carrinho.itens.append(VendaItem(produto.id, produto.descricao, qtd, produto.preco))

        carrinho.total = round(sum(i.qtd * i.preco for i in carrinho.itens), 2)
        Persistencia.salvar(ARQ_VENDAS, vendas)

    @staticmethod
    def comprar_carrinho(id_cliente: int):
        vendas = View.venda_listar_todas()
        carrinho = next((v for v in vendas if v.id_cliente == id_cliente and v.carrinho), None)

        if not carrinho or not carrinho.itens:
            raise ValueError("O carrinho está vazio.")

        prods = View.produto_listar()
        for item in carrinho.itens:
            prod = next((p for p in prods if p.id == item.id_produto), None)
            if not prod or prod.estoque < item.qtd:
                raise ValueError(f"Estoque insuficiente para o produto '{item.descricao}'.")
            prod.estoque -= item.qtd

        carrinho.carrinho = False
        carrinho.data = datetime.now().strftime("%d/%m/%Y %H:%M")
        carrinho.total = round(sum(i.qtd * i.preco for i in carrinho.itens), 2)

        Persistencia.salvar(ARQ_PRODUTOS, prods)
        Persistencia.salvar(ARQ_VENDAS, vendas)

    @staticmethod
    def listar_minhas_compras(id_cliente: int):
        return [v for v in View.venda_listar_todas() if v.id_cliente == id_cliente and not v.carrinho]

    @staticmethod
    def listar_vendas_finalizadas():
        return [v for v in View.venda_listar_todas() if not v.carrinho]