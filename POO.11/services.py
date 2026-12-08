from datetime import datetime
from models import Cliente, Categoria, Produto, Venda, VendaItem
from dao import ClienteDAO, CategoriaDAO, ProdutoDAO, VendaDAO, VendaItemDAO


class View:
    @staticmethod
    def cliente_inserir(nome: str, email: str, senha: str):
        novo = Cliente(0, nome, email, senha)
        for c in ClienteDAO.listar():
            if c.get_email() == novo.get_email():
                raise ValueError("Já existe um cliente cadastrado com este e-mail.")
        ClienteDAO.inserir(novo)

    @staticmethod
    def cliente_atualizar(id: int, nome: str, email: str, senha: str):
        atualizado = Cliente(id, nome, email, senha)
        for c in ClienteDAO.listar():
            if c.get_email() == atualizado.get_email() and c.get_id() != id:
                raise ValueError("Outro cliente já utiliza este e-mail.")
        ClienteDAO.atualizar(atualizado)

    @staticmethod
    def cliente_excluir(id: int):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id:
                raise ValueError("Não é possível excluir cliente com carrinho ativo ou compras realizadas.")
        ClienteDAO.excluir(Cliente(id, "temp", "temp@temp.com", "123"))

    @staticmethod
    def categoria_inserir(descricao: str):
        nova = Categoria(0, descricao)
        for cat in CategoriaDAO.listar():
            if cat.get_descricao().lower() == nova.get_descricao().lower():
                raise ValueError("Já existe uma categoria com esta descrição.")
        CategoriaDAO.inserir(nova)

    @staticmethod
    def categoria_excluir(id: int):
        for p in ProdutoDAO.listar():
            if p.get_id_categoria() == id:
                raise ValueError("Não é possível excluir categoria que possui produtos vinculados.")
        CategoriaDAO.excluir(Categoria(id, "temp"))

    @staticmethod
    def produto_inserir(descricao: str, preco: float, estoque: int, id_categoria: int):
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria informada não existe.")
        novo = Produto(0, descricao, preco, estoque, id_categoria)
        for p in ProdutoDAO.listar():
            if p.get_descricao().lower() == novo.get_descricao().lower():
                raise ValueError("Já existe um produto com esta descrição.")
        ProdutoDAO.inserir(novo)

    @staticmethod
    def produto_reajustar_preco(id_produto: int, percentual: float):
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        prod = ProdutoDAO.listar_id(id_produto)
        if not prod:
            raise ValueError("Produto não encontrado.")
        novo_preco = prod.get_preco() * (1 + percentual / 100)
        prod.set_preco(novo_preco)
        ProdutoDAO.atualizar(prod)

    @staticmethod
    def produto_excluir(id: int):
        for item in VendaItemDAO.listar():
            if item.get_id_produto() == id:
                raise ValueError("Não é possível excluir produto presente em carrinhos ou vendas.")
        ProdutoDAO.excluir(Produto(id, "temp", 1.0, 0, 1))

    @staticmethod
    def inserir_produto_carrinho(id_cliente: int, id_produto: int, qtd: int):
        prod = ProdutoDAO.listar_id(id_produto)
        if not prod:
            raise ValueError("Produto não encontrado.")
        if qtd <= 0:
            raise ValueError("Quantidade deve ser maior que zero.")
        if prod.get_estoque() < qtd:
            raise ValueError(f"Estoque insuficiente. Disponível: {prod.get_estoque()}")

        carrinho = next((v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and v.is_carrinho()), None)
        if not carrinho:
            carrinho = Venda(0, datetime.now(), True, 0.0, id_cliente)
            VendaDAO.inserir(carrinho)

        item = VendaItem(0, qtd, prod.get_preco(), carrinho.get_id(), id_produto)
        VendaItemDAO.inserir(item)

    @staticmethod
    def comprar_carrinho(id_cliente: int):
        carrinho = next((v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and v.is_carrinho()), None)
        if not carrinho:
            raise ValueError("Carrinho vazio ou inexistente.")

        itens = [i for i in VendaItemDAO.listar() if i.get_id_venda() == carrinho.get_id()]
        if not itens:
            raise ValueError("Não há itens no carrinho para finalizar a compra.")

        total = 0.0
        for item in itens:
            prod = ProdutoDAO.listar_id(item.get_id_produto())
            if prod.get_estoque() < item.get_qtd():
                raise ValueError(f"Estoque insuficiente para o produto '{prod.get_descricao()}'.")
            prod.set_estoque(prod.get_estoque() - item.get_qtd())
            ProdutoDAO.atualizar(prod)
            total += item.get_preco() * item.get_qtd()

        carrinho.set_carrinho(False)
        carrinho.set_data(datetime.now())
        carrinho.set_total(total)
        VendaDAO.atualizar(carrinho)