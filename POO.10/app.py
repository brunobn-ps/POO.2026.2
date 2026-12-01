import streamlit as st
import pandas as pd
from views import View

st.set_page_config(page_title="Sistema de Comércio Eletrônico", page_icon="🛒", layout="wide")

View.inicializar_admin()

if "usuario_id" not in st.session_state:
    st.session_state["usuario_id"] = None
    st.session_state["usuario_nome"] = None
    st.session_state["usuario_email"] = None


def pagina_entrar():
    st.header("🔐 Entrar no Sistema")
    with st.form("form_login"):
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        if st.form_submit_button("Entrar"):
            user = View.cliente_autenticar(email, senha)
            if user:
                st.session_state["usuario_id"] = user.id
                st.session_state["usuario_nome"] = user.nome
                st.session_state["usuario_email"] = user.email
                st.rerun()
            else:
                st.error("E-mail ou senha inválidos.")


def pagina_abrir_conta():
    st.header("📝 Abrir Conta (Cadastro de Cliente)")
    with st.form("form_cadastro"):
        nome = st.text_input("Nome completo")
        email = st.text_input("E-mail")
        fone = st.text_input("Telefone")
        senha = st.text_input("Senha", type="password")
        if st.form_submit_button("Cadastrar"):
            if not nome or not email or not senha:
                st.warning("Preencha todos os campos obrigatórios.")
            else:
                try:
                    View.cliente_inserir(nome, email, fone, senha)
                    st.success("Conta criada com sucesso! Vá para 'Entrar no sistema' para fazer login.")
                except ValueError as e:
                    st.error(str(e))


def pagina_manter_categorias():
    st.header("📂 Manter Cadastro de Categorias")
    tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

    cats = View.categoria_listar()
    with tab1:
        if cats:
            st.dataframe(pd.DataFrame([c.to_dict() for c in cats]), use_container_width=True, hide_index=True)
        else:
            st.info("Nenhuma categoria cadastrada.")

    with tab2:
        with st.form("ins_cat"):
            desc = st.text_input("Descrição da Categoria")
            if st.form_submit_button("Inserir"):
                if desc:
                    View.categoria_inserir(desc)
                    st.success("Categoria inserida!")
                    st.rerun()

    with tab3:
        if cats:
            op = st.selectbox("Selecione a categoria", cats, format_func=lambda c: f"{c.id} - {c.descricao}")
            nova_desc = st.text_input("Nova descrição", value=op.descricao)
            if st.button("Atualizar Categoria"):
                View.categoria_atualizar(op.id, nova_desc)
                st.success("Categoria atualizada!")
                st.rerun()

    with tab4:
        if cats:
            op = st.selectbox("Categoria para excluir", cats, format_func=lambda c: f"{c.id} - {c.descricao}", key="del_cat")
            if st.button("Excluir Categoria"):
                View.categoria_excluir(op.id)
                st.success("Categoria excluída!")
                st.rerun()


def pagina_manter_produtos():
    st.header("📦 Manter Cadastro de Produtos")
    cats = View.categoria_listar()
    mapa_cats = {c.id: c.descricao for c in cats}
    prods = View.produto_listar()

    tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

    with tab1:
        if prods:
            dados = [{
                "ID": p.id,
                "Descrição": p.descricao,
                "Preço (R$)": f"{p.preco:.2f}",
                "Estoque": p.estoque,
                "Categoria": mapa_cats.get(p.id_categoria, "Sem categoria")
            } for p in prods]
            st.dataframe(pd.DataFrame(dados), use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum produto cadastrado.")

    with tab2:
        if not cats:
            st.warning("Cadastre uma categoria antes de inserir produtos.")
        else:
            with st.form("ins_prod"):
                desc = st.text_input("Descrição")
                preco = st.number_input("Preço (R$)", min_value=0.01, step=0.50)
                estoque = st.number_input("Estoque", min_value=0, step=1)
                cat = st.selectbox("Categoria", cats, format_func=lambda c: c.descricao)
                if st.form_submit_button("Inserir Produto"):
                    View.produto_inserir(desc, preco, estoque, cat.id)
                    st.success("Produto cadastrado!")
                    st.rerun()

    with tab3:
        if prods and cats:
            op = st.selectbox("Produto", prods, format_func=lambda p: f"{p.id} - {p.descricao}")
            desc = st.text_input("Descrição", value=op.descricao)
            preco = st.number_input("Preço (R$)", min_value=0.01, value=float(op.preco), step=0.50)
            estoque = st.number_input("Estoque", min_value=0, value=int(op.estoque), step=1)
            idx_cat = next((i for i, c in enumerate(cats) if c.id == op.id_categoria), 0)
            cat = st.selectbox("Categoria", cats, index=idx_cat, format_func=lambda c: c.descricao, key="upd_p_cat")
            if st.button("Atualizar Produto"):
                View.produto_atualizar(op.id, desc, preco, estoque, cat.id)
                st.success("Produto atualizado!")
                st.rerun()

    with tab4:
        if prods:
            op = st.selectbox("Produto para excluir", prods, format_func=lambda p: f"{p.id} - {p.descricao}", key="del_prod")
            if st.button("Excluir Produto"):
                View.produto_excluir(op.id)
                st.success("Produto excluído!")
                st.rerun()


def pagina_manter_clientes():
    st.header("👥 Manter Cadastro de Clientes")
    clientes = View.cliente_listar()
    tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

    with tab1:
        dados = [{"ID": c.id, "Nome": c.nome, "E-mail": c.email, "Telefone": c.fone} for c in clientes]
        st.dataframe(pd.DataFrame(dados), use_container_width=True, hide_index=True)

    with tab2:
        with st.form("ins_cli"):
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            fone = st.text_input("Telefone")
            senha = st.text_input("Senha", type="password")
            if st.form_submit_button("Inserir"):
                try:
                    View.cliente_inserir(nome, email, fone, senha)
                    st.success("Cliente cadastrado!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    with tab3:
        op = st.selectbox("Cliente", clientes, format_func=lambda c: f"{c.id} - {c.nome} ({c.email})")
        nome = st.text_input("Nome", value=op.nome)
        email = st.text_input("E-mail", value=op.email)
        fone = st.text_input("Telefone", value=op.fone)
        senha = st.text_input("Senha", value=op.senha, type="password")
        if st.button("Atualizar Cliente"):
            View.cliente_atualizar(op.id, nome, email, fone, senha)
            st.success("Cliente atualizado!")
            st.rerun()

    with tab4:
        clientes_excluiveis = [c for c in clientes if c.email != "admin"]
        if clientes_excluiveis:
            op = st.selectbox("Cliente para excluir", clientes_excluiveis, format_func=lambda c: f"{c.id} - {c.nome}", key="del_cli")
            if st.button("Excluir Cliente"):
                View.cliente_excluir(op.id)
                st.success("Cliente excluído!")
                st.rerun()


def pagina_reajustar_precos():
    st.header("📈 Reajustar Preço de Produtos")
    percentual = st.number_input("Percentual de reajuste (%)", value=10.0, step=1.0, help="Use valores negativos para desconto.")
    if st.button("Aplicar Reajuste"):
        View.produto_reajustar_preco(percentual)
        st.success(f"Preços reajustados em {percentual}% com sucesso!")


def pagina_listar_vendas():
    st.header("💰 Listar Todas as Vendas")
    vendas = View.listar_vendas_finalizadas()
    clientes = {c.id: c.nome for c in View.cliente_listar()}

    if not vendas:
        st.info("Nenhuma venda realizada até o momento.")
        return

    for v in vendas:
        with st.expander(f"Pedido #{v.id} | Cliente: {clientes.get(v.id_cliente, 'Desconhecido')} | Data: {v.data} | Total: R$ {v.total:.2f}"):
            df_itens = pd.DataFrame([{
                "Produto": i.descricao,
                "Qtd": i.qtd,
                "Preço Unit. (R$)": f"{i.preco:.2f}",
                "Subtotal (R$)": f"{(i.qtd * i.preco):.2f}"
            } for i in v.itens])
            st.table(df_itens)


def pagina_listar_produtos():
    st.header("🛍️ Produtos Disponíveis")
    prods = View.produto_listar()
    cats = {c.id: c.descricao for c in View.categoria_listar()}

    if not prods:
        st.info("Nenhum produto disponível no momento.")
        return

    dados = [{
        "ID": p.id,
        "Produto": p.descricao,
        "Categoria": cats.get(p.id_categoria, "-"),
        "Preço (R$)": f"{p.preco:.2f}",
        "Em Estoque": p.estoque
    } for p in prods]
    st.dataframe(pd.DataFrame(dados), use_container_width=True, hide_index=True)


def pagina_inserir_carrinho():
    st.header("➕ Inserir Produto no Carrinho")
    prods_disponiveis = [p for p in View.produto_listar() if p.estoque > 0]

    if not prods_disponiveis:
        st.warning("Não há produtos com estoque disponível.")
        return

    prod = st.selectbox(
        "Escolha o produto",
        prods_disponiveis,
        format_func=lambda p: f"{p.descricao} — R$ {p.preco:.2f} ({p.estoque} disponíveis)"
    )
    qtd = st.number_input("Quantidade", min_value=1, max_value=prod.estoque, value=1, step=1)

    if st.button("Adicionar ao Carrinho"):
        try:
            View.inserir_produto_carrinho(st.session_state["usuario_id"], prod.id, qtd)
            st.success(f"{qtd}x '{prod.descricao}' adicionado(s) ao carrinho!")
        except ValueError as e:
            st.error(str(e))


def pagina_visualizar_comprar_carrinho():
    st.header("🛒 Meu Carrinho")
    carrinho = View.obter_carrinho_cliente(st.session_state["usuario_id"])

    if not carrinho.itens:
        st.info("Seu carrinho está vazio.")
        return

    dados = [{
        "Produto": i.descricao,
        "Quantidade": i.qtd,
        "Preço Unitário (R$)": f"{i.preco:.2f}",
        "Subtotal (R$)": f"{(i.qtd * i.preco):.2f}"
    } for i in carrinho.itens]

    st.table(pd.DataFrame(dados))
    st.subheader(f"Total do Carrinho: R$ {carrinho.total:.2f}")

    if st.button("✅ Comprar o Carrinho", type="primary"):
        try:
            View.comprar_carrinho(st.session_state["usuario_id"])
            st.success("Compra realizada com sucesso! Obrigado pela preferência.")
            st.rerun()
        except ValueError as e:
            st.error(str(e))


def pagina_listar_minhas_compras():
    st.header("🧾 Minhas Compras")
    compras = View.listar_minhas_compras(st.session_state["usuario_id"])

    if not compras:
        st.info("Você ainda não realizou nenhuma compra.")
        return

    for c in compras:
        with st.expander(f"Pedido #{c.id} — Data: {c.data} — Total: R$ {c.total:.2f}"):
            df = pd.DataFrame([{
                "Produto": i.descricao,
                "Quantidade": i.qtd,
                "Preço Unit. (R$)": f"{i.preco:.2f}",
                "Subtotal (R$)": f"{(i.qtd * i.preco):.2f}"
            } for i in c.itens])
            st.table(df)


def main():
    st.sidebar.title("Menu Principal")

    if st.session_state["usuario_id"] is None:
        st.sidebar.info("Bem-vindo, Visitante!")
        opcao = st.sidebar.radio("Navegação", ["Entrar no sistema", "Abrir conta"])

        if opcao == "Entrar no sistema":
            pagina_entrar()
        elif opcao == "Abrir conta":
            pagina_abrir_conta()

    elif st.session_state["usuario_email"] == "admin":
        st.sidebar.success(f"Logado como: {st.session_state['usuario_nome']} (Admin)")
        opcao = st.sidebar.radio("Operações do Admin", [
            "Manter categorias",
            "Manter produtos",
            "Manter clientes",
            "Reajustar preço de produtos",
            "Listar as vendas"
        ])

        if opcao == "Manter categorias":
            pagina_manter_categorias()
        elif opcao == "Manter produtos":
            pagina_manter_produtos()
        elif opcao == "Manter clientes":
            pagina_manter_clientes()
        elif opcao == "Reajustar preço de produtos":
            pagina_reajustar_precos()
        elif opcao == "Listar as vendas":
            pagina_listar_vendas()

        st.sidebar.divider()
        if st.sidebar.button("🚪 Sair do sistema"):
            st.session_state["usuario_id"] = None
            st.session_state["usuario_nome"] = None
            st.session_state["usuario_email"] = None
            st.rerun()

    else:
        st.sidebar.success(f"Olá, {st.session_state['usuario_nome']}!")
        opcao = st.sidebar.radio("Operações do Cliente", [
            "Listar produtos",
            "Inserir produto no carrinho",
            "Visualizar / Comprar o carrinho",
            "Listar minhas compras"
        ])

        if opcao == "Listar produtos":
            pagina_listar_produtos()
        elif opcao == "Inserir produto no carrinho":
            pagina_inserir_carrinho()
        elif opcao == "Visualizar / Comprar o carrinho":
            pagina_visualizar_comprar_carrinho()
        elif opcao == "Listar minhas compras":
            pagina_listar_minhas_compras()

        st.sidebar.divider()
        if st.sidebar.button("🚪 Sair do sistema"):
            st.session_state["usuario_id"] = None
            st.session_state["usuario_nome"] = None
            st.session_state["usuario_email"] = None
            st.rerun()


if __name__ == "__main__":
    main()