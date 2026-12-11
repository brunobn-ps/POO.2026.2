from datetime import datetime
from models import Cliente, Categoria, Produto, Entregador, Venda, VendaItem
from dao import ClienteDAO, CategoriaDAO, ProdutoDAO, EntregadorDAO, VendaDAO, VendaItemDAO


class View:
    @staticmethod
    def iniciar_admin():
        for c in ClienteDAO.listar():
            if c.get_email() == "admin@admin.com":
                return
        ClienteDAO.inserir(Cliente(0, "Administrador", "admin@admin.com", "1234"))

    @staticmethod
    def autenticar(email: str, senha: str):
        View.iniciar_admin()
        email_limpo = email.strip().lower()

        for c in ClienteDAO.listar():
            if c.get_email() == email_limpo and c.get_senha() == senha:
                perfil = "admin" if email_limpo == "admin@admin.com" else "cliente"
                return {"id": c.get_id(), "nome": c.get_nome(), "email": c.get_email(), "perfil": perfil}

        for e in EntregadorDAO.listar():
            if e.get_email() == email_limpo and e.get_senha() == senha:
                return {"id": e.get_id(), "nome": e.get_nome(), "email": e.get_email(), "perfil": "entregador"}

        return None

    @staticmethod
    def cliente_listar():
        return [c for c in ClienteDAO.listar() if c.get_email() != "admin@admin.com"]

    @staticmethod
    def cliente_listar_id(id: int):
        return ClienteDAO.listar_id(id)

    @staticmethod
    def cliente_inserir(nome: str, email: str, senha: str):
        novo = Cliente(0, nome, email, senha)
        for c in ClienteDAO.listar():
            if c.get_email() == novo.get_email():
                raise ValueError("Já existe um cliente cadastrado com este e-mail.")
        for e in EntregadorDAO.listar():
            if e.get_email() == novo.get_email():
                raise ValueError("Este e-mail já está em uso por um entregador.")
        ClienteDAO.inserir(novo)

    @staticmethod
    def cliente_atualizar(id: int, nome: str, email: str, senha: str):
        atualizado = Cliente(id, nome, email, senha)
        for c in ClienteDAO.listar():
            if c.get_email() == atualizado.get_email() and c.get_id() != id:
                raise ValueError("Outro usuário já utiliza este e-mail.")
        ClienteDAO.atualizar(atualizado)

    @staticmethod
    def cliente_excluir(id: int):
        for v in VendaDAO.listar():
            if v.get_id_cliente() == id:
                raise ValueError("Não é possível excluir cliente com carrinho ativo ou compras realizadas.")
        ClienteDAO.excluir(Cliente(id, "temp", "temp@temp.com", "123"))

    @staticmethod
    def entregador_listar():
        return EntregadorDAO.listar()

    @staticmethod
    def entregador_listar_id(id: int):
        return EntregadorDAO.listar_id(id)

    @staticmethod
    def entregador_inserir(nome: str, email: str, fone: str, veiculo: str, senha: str):
        novo = Entregador(0, nome, email, fone, veiculo, senha)
        for e in EntregadorDAO.listar():
            if e.get_email() == novo.get_email():
                raise ValueError("Já existe um entregador cadastrado com este e-mail.")
        for c in ClienteDAO.listar():
            if c.get_email() == novo.get_email():
                raise ValueError("Este e-mail já está em uso por um cliente.")
        EntregadorDAO.inserir(novo)

    @staticmethod
    def entregador_atualizar(id: int, nome: str, email: str, fone: str, veiculo: str, senha: str):
        atualizado = Entregador(id, nome, email, fone, veiculo, senha)
        for e in EntregadorDAO.listar():
            if e.get_email() == atualizado.get_email() and e.get_id() != id:
                raise ValueError("Outro entregador já utiliza este e-mail.")
        EntregadorDAO.atualizar(atualizado)

    @staticmethod
    def entregador_excluir(id: int):
        for v in VendaDAO.listar():
            if v.get_id_entregador() == id:
                raise ValueError("Não é possível excluir entregador vinculado a pedidos.")
        EntregadorDAO.excluir(Entregador(id, "temp", "temp@temp.com", "000", "Moto", "123"))

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.listar()

    @staticmethod
    def categoria_listar_id(id: int):
        return CategoriaDAO.listar_id(id)

    @staticmethod
    def categoria_inserir(descricao: str):
        nova = Categoria(0, descricao)
        for cat in CategoriaDAO.listar():
            if cat.get_descricao().lower() == nova.get_descricao().lower():
                raise ValueError("Já existe uma categoria com esta descrição.")
        CategoriaDAO.inserir(nova)

    @staticmethod
    def categoria_atualizar(id: int, descricao: str):
        atualizada = Categoria(id, descricao)
        CategoriaDAO.atualizar(atualizada)

    @staticmethod
    def categoria_excluir(id: int):
        for p in ProdutoDAO.listar():
            if p.get_id_categoria() == id:
                raise ValueError("Não é possível excluir categoria que possui produtos vinculados.")
        CategoriaDAO.excluir(Categoria(id, "temp"))

    @staticmethod
    def produto_listar():
        return ProdutoDAO.listar()

    @staticmethod
    def produto_listar_id(id: int):
        return ProdutoDAO.listar_id(id)

    @staticmethod
    def produto_inserir(descricao: str, preco: float, estoque: int, id_categoria: int, imagem: str = ""):
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria informada não existe.")
        novo = Produto(0, descricao, preco, estoque, id_categoria, imagem)
        for p in ProdutoDAO.listar():
            if p.get_descricao().lower() == novo.get_descricao().lower():
                raise ValueError("Já existe um produto com esta descrição.")
        ProdutoDAO.inserir(novo)

    @staticmethod
    def produto_atualizar(id: int, descricao: str, preco: float, estoque: int, id_categoria: int, imagem: str = ""):
        if CategoriaDAO.listar_id(id_categoria) is None:
            raise ValueError("Categoria informada não existe.")
        atualizado = Produto(id, descricao, preco, estoque, id_categoria, imagem)
        ProdutoDAO.atualizar(atualizado)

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
    def carrinho_listar_itens(id_cliente: int):
        carrinho = next((v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and v.is_carrinho()), None)
        if not carrinho:
            return []
        return [i for i in VendaItemDAO.listar() if i.get_id_venda() == carrinho.get_id()]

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
            carrinho = Venda(0, datetime.now(), True, 0.0, id_cliente, 0, "Carrinho")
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
        carrinho.set_status("Pedido realizado")
        VendaDAO.atualizar(carrinho)

    @staticmethod
    def venda_listar_itens(id_venda: int):
        return [i for i in VendaItemDAO.listar() if i.get_id_venda() == id_venda]

    @staticmethod
    def cliente_listar_compras(id_cliente: int):
        return [v for v in VendaDAO.listar() if v.get_id_cliente() == id_cliente and not v.is_carrinho()]

    @staticmethod
    def admin_listar_vendas():
        return [v for v in VendaDAO.listar() if not v.is_carrinho()]

    @staticmethod
    def distribuir_entrega(id_venda: int, id_entregador: int):
        venda = VendaDAO.listar_id(id_venda)
        if not venda or venda.is_carrinho():
            raise ValueError("Pedido inválido.")
        entregador = EntregadorDAO.listar_id(id_entregador)
        if not entregador:
            raise ValueError("Entregador não encontrado.")
        if venda.get_status() == "Pedido entregue":
            raise ValueError("Este pedido já foi entregue.")

        venda.set_id_entregador(id_entregador)
        venda.set_status("Pedido enviado")
        VendaDAO.atualizar(venda)

    @staticmethod
    def entregador_listar_entregas(id_entregador: int):
        return [v for v in VendaDAO.listar() if not v.is_carrinho() and v.get_id_entregador() == id_entregador]

    @staticmethod
    def confirmar_entrega(id_venda: int, id_entregador: int):
        venda = VendaDAO.listar_id(id_venda)
        if not venda:
            raise ValueError("Pedido não encontrado.")
        if venda.get_id_entregador() != id_entregador:
            raise ValueError("Este pedido não está atribuído a você.")
        if venda.get_status() != "Pedido enviado":
            raise ValueError("Apenas pedidos com status 'Pedido enviado' podem ser confirmados.")

        venda.set_status("Pedido entregue")
        VendaDAO.atualizar(venda)