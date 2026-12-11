import os
import streamlit as st
from services import View

st.set_page_config(page_title="Comércio Eletrônico - POO", page_icon="🛒", layout="wide")


def salvar_imagem_upload(arquivo) -> str:
    if arquivo is None:
        return ""
    os.makedirs("imagens", exist_ok=True)
    caminho = os.path.join("imagens", arquivo.name)
    with open(caminho, "wb") as f:
        f.write(arquivo.getbuffer())
    return caminho


def exibir_imagem_produto(caminho: str, largura: int = 120):
    if caminho and (caminho.startswith("http") or os.path.exists(caminho)):
        st.image(caminho, width=largura)
    else:
        st.caption("Sem imagem")


def tela_visitante():
    st.title("🛒 Sistema de Comércio Eletrônico")
    menu = st.sidebar.radio("Menu Visitante", ["Entrar no sistema", "Abrir conta"])

    if menu == "Entrar no sistema":
        st.subheader("Entrar no sistema")
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        if st.button("Entrar"):
            usuario = View.autenticar(email, senha)
            if usuario:
                st.session_state["usuario"] = usuario
                st.rerun()
            else:
                st.error("E-mail ou senha inválidos.")
        st.info("💡 Dica Admin: `admin@admin.com` | Senha: `1234`")

    elif menu == "Abrir conta":
        st.subheader("Abrir nova conta")
        tipo = st.radio("Tipo de cadastro", ["Cliente", "Entregador"], horizontal=True)
        nome = st.text_input("Nome completo")
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        fone = ""
        veiculo = ""
        if tipo == "Entregador":
            fone = st.text_input("Telefone / WhatsApp")
            veiculo = st.selectbox("Veículo", ["Moto", "Carro", "Bicicleta", "Van"])

        if st.button("Criar conta"):
            try:
                if tipo == "Cliente":
                    View.cliente_inserir(nome, email, senha)
                else:
                    View.entregador_inserir(nome, email, fone, veiculo, senha)
                st.success(f"Conta de {tipo} criada com sucesso! Vá para 'Entrar no sistema'.")
            except ValueError as e:
                st.error(str(e))


def tela_admin():
    st.sidebar.title(f"Admin: {st.session_state['usuario']['nome']}")
    menu = st.sidebar.radio("Menu Admin", [
        "Dashboard (Resumo)",
        "Manter Categorias",
        "Manter Produtos",
        "Reajustar Preço",
        "Manter Clientes",
        "Manter Entregadores",
        "Distribuir Entrega",
        "Listar Vendas",
        "Sair do Sistema"
    ])

    if menu == "Sair do Sistema":
        del st.session_state["usuario"]
        st.rerun()

    elif menu == "Dashboard (Resumo)":
        st.header("📊 Dashboard de Vendas e Entregas")
        vendas = View.admin_listar_vendas()
        produtos = View.produto_listar()
        entregadores = View.entregador_listar()

        faturamento = sum(v.get_total() for v in vendas)
        realizados = sum(1 for v in vendas if v.get_status() == "Pedido realizado")
        enviados = sum(1 for v in vendas if v.get_status() == "Pedido enviado")
        entregues = sum(1 for v in vendas if v.get_status() == "Pedido entregue")

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Faturamento Total", f"R$ {faturamento:.2f}")
        c2.metric("Aguardando Envio", realizados)
        c3.metric("Em Rota (Enviados)", enviados)
        c4.metric("Entregues", entregues)

        st.divider()
        st.subheader("Status dos Pedidos")
        st.bar_chart({
            "Quantidade": {
                "Pedido realizado": realizados,
                "Pedido enviado": enviados,
                "Pedido entregue": entregues
            }
        })
        st.caption(f"Total de produtos cadastrados: {len(produtos)} | Entregadores ativos: {len(entregadores)}")

    elif menu == "Manter Categorias":
        st.header("Manter Cadastro de Categorias")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

        with tab1:
            cats = View.categoria_listar()
            if cats:
                st.table([{"ID": c.get_id(), "Descrição": c.get_descricao()} for c in cats])
            else:
                st.info("Nenhuma categoria cadastrada.")

        with tab2:
            desc = st.text_input("Descrição da categoria")
            if st.button("Inserir Categoria"):
                try:
                    View.categoria_inserir(desc)
                    st.success("Categoria inserida!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        with tab3:
            cats = View.categoria_listar()
            if cats:
                cat_sel = st.selectbox("Selecione a categoria", cats, format_func=lambda c: f"{c.get_id()} - {c.get_descricao()}")
                nova_desc = st.text_input("Nova descrição", value=cat_sel.get_descricao())
                if st.button("Atualizar Categoria"):
                    try:
                        View.categoria_atualizar(cat_sel.get_id(), nova_desc)
                        st.success("Categoria atualizada!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

        with tab4:
            cats = View.categoria_listar()
            if cats:
                cat_sel = st.selectbox("Categoria para excluir", cats, format_func=lambda c: f"{c.get_id()} - {c.get_descricao()}", key="exc_cat")
                if st.button("Excluir Categoria"):
                    try:
                        View.categoria_excluir(cat_sel.get_id())
                        st.success("Categoria excluída!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

    elif menu == "Manter Produtos":
        st.header("Manter Cadastro de Produtos")
        cats = View.categoria_listar()
        if not cats:
            st.warning("Cadastre pelo menos uma categoria antes de gerenciar produtos.")
            return

        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

        with tab1:
            prods = View.produto_listar()
            for p in prods:
                cat = View.categoria_listar_id(p.get_id_categoria())
                col_img, col_info = st.columns([1, 4])
                with col_img:
                    exibir_imagem_produto(p.get_imagem(), 100)
                with col_info:
                    st.markdown(f"**#{p.get_id()} - {p.get_descricao()}**")
                    st.write(f"Preço: R$ {p.get_preco():.2f} | Estoque: {p.get_estoque()} | Categoria: {cat.get_descricao() if cat else '-'}")
                st.divider()

        with tab2:
            desc = st.text_input("Descrição do produto")
            preco = st.number_input("Preço (R$)", min_value=0.01, step=1.0)
            estoque = st.number_input("Estoque", min_value=0, step=1)
            cat_sel = st.selectbox("Categoria", cats, format_func=lambda c: c.get_descricao())
            arquivo_img = st.file_uploader("Imagem do produto (PNG/JPG)", type=["png", "jpg", "jpeg"])
            url_img = st.text_input("Ou cole uma URL da imagem (opcional)")

            if st.button("Inserir Produto"):
                try:
                    caminho_img = salvar_imagem_upload(arquivo_img) if arquivo_img else url_img
                    View.produto_inserir(desc, preco, estoque, cat_sel.get_id(), caminho_img)
                    st.success("Produto inserido com sucesso!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        with tab3:
            prods = View.produto_listar()
            if prods:
                p_sel = st.selectbox("Produto", prods, format_func=lambda p: f"{p.get_id()} - {p.get_descricao()}")
                desc = st.text_input("Descrição", value=p_sel.get_descricao())
                preco = st.number_input("Preço (R$)", min_value=0.01, value=float(p_sel.get_preco()))
                estoque = st.number_input("Estoque", min_value=0, value=int(p_sel.get_estoque()))
                cat_sel = st.selectbox("Categoria", cats, format_func=lambda c: c.get_descricao(), key="att_cat_prod")
                arquivo_img = st.file_uploader("Nova imagem (opcional)", type=["png", "jpg", "jpeg"], key="att_img_prod")

                if st.button("Atualizar Produto"):
                    try:
                        caminho_img = salvar_imagem_upload(arquivo_img) if arquivo_img else p_sel.get_imagem()
                        View.produto_atualizar(p_sel.get_id(), desc, preco, estoque, cat_sel.get_id(), caminho_img)
                        st.success("Produto atualizado!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

        with tab4:
            prods = View.produto_listar()
            if prods:
                p_sel = st.selectbox("Produto para excluir", prods, format_func=lambda p: f"{p.get_id()} - {p.get_descricao()}", key="exc_prod")
                if st.button("Excluir Produto"):
                    try:
                        View.produto_excluir(p_sel.get_id())
                        st.success("Produto excluído!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

    elif menu == "Reajustar Preço":
        st.header("Reajustar Preço de Produtos")
        prods = View.produto_listar()
        if prods:
            p_sel = st.selectbox("Produto", prods, format_func=lambda p: f"{p.get_descricao()} (Atual: R$ {p.get_preco():.2f})")
            perc = st.number_input("Percentual de reajuste (%)", value=10.0, step=1.0)
            if st.button("Aplicar Reajuste"):
                try:
                    View.produto_reajustar_preco(p_sel.get_id(), perc)
                    st.success("Preço reajustado com sucesso!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    elif menu == "Manter Clientes":
        st.header("Manter Cadastro de Clientes")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

        with tab1:
            clientes = View.cliente_listar()
            st.table([{"ID": c.get_id(), "Nome": c.get_nome(), "E-mail": c.get_email()} for c in clientes])

        with tab2:
            nome = st.text_input("Nome")
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            if st.button("Inserir Cliente"):
                try:
                    View.cliente_inserir(nome, email, senha)
                    st.success("Cliente cadastrado!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        with tab3:
            clientes = View.cliente_listar()
            if clientes:
                c_sel = st.selectbox("Cliente", clientes, format_func=lambda c: f"{c.get_id()} - {c.get_nome()}")
                nome = st.text_input("Nome", value=c_sel.get_nome(), key="att_cli_n")
                email = st.text_input("E-mail", value=c_sel.get_email(), key="att_cli_e")
                senha = st.text_input("Senha", value=c_sel.get_senha(), type="password", key="att_cli_s")
                if st.button("Atualizar Cliente"):
                    try:
                        View.cliente_atualizar(c_sel.get_id(), nome, email, senha)
                        st.success("Cliente atualizado!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

        with tab4:
            clientes = View.cliente_listar()
            if clientes:
                c_sel = st.selectbox("Cliente para excluir", clientes, format_func=lambda c: f"{c.get_id()} - {c.get_nome()}", key="exc_cli")
                if st.button("Excluir Cliente"):
                    try:
                        View.cliente_excluir(c_sel.get_id())
                        st.success("Cliente excluído!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

    elif menu == "Manter Entregadores":
        st.header("Manter Cadastro de Entregadores")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])

        with tab1:
            ents = View.entregador_listar()
            st.table([{"ID": e.get_id(), "Nome": e.get_nome(), "E-mail": e.get_email(), "Fone": e.get_fone(), "Veículo": e.get_veiculo()} for e in ents])

        with tab2:
            nome = st.text_input("Nome do entregador")
            email = st.text_input("E-mail")
            fone = st.text_input("Telefone")
            veiculo = st.selectbox("Veículo", ["Moto", "Carro", "Bicicleta", "Van"])
            senha = st.text_input("Senha", type="password")
            if st.button("Inserir Entregador"):
                try:
                    View.entregador_inserir(nome, email, fone, veiculo, senha)
                    st.success("Entregador cadastrado!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        with tab3:
            ents = View.entregador_listar()
            if ents:
                e_sel = st.selectbox("Entregador", ents, format_func=lambda e: f"{e.get_id()} - {e.get_nome()}")
                nome = st.text_input("Nome", value=e_sel.get_nome(), key="att_ent_n")
                email = st.text_input("E-mail", value=e_sel.get_email(), key="att_ent_e")
                fone = st.text_input("Telefone", value=e_sel.get_fone(), key="att_ent_f")
                veiculo = st.text_input("Veículo", value=e_sel.get_veiculo(), key="att_ent_v")
                senha = st.text_input("Senha", value=e_sel.get_senha(), type="password", key="att_ent_s")
                if st.button("Atualizar Entregador"):
                    try:
                        View.entregador_atualizar(e_sel.get_id(), nome, email, fone, veiculo, senha)
                        st.success("Entregador atualizado!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

        with tab4:
            ents = View.entregador_listar()
            if ents:
                e_sel = st.selectbox("Entregador para excluir", ents, format_func=lambda e: f"{e.get_id()} - {e.get_nome()}", key="exc_ent")
                if st.button("Excluir Entregador"):
                    try:
                        View.entregador_excluir(e_sel.get_id())
                        st.success("Entregador excluído!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))

    elif menu == "Distribuir Entrega":
        st.header("🚚 Distribuir Entrega")
        pedidos = [v for v in View.admin_listar_vendas() if v.get_status() != "Pedido entregue"]
        entregadores = View.entregador_listar()

        if not pedidos:
            st.info("Não há pedidos pendentes para distribuição.")
        elif not entregadores:
            st.warning("Cadastre um entregador primeiro.")
        else:
            p_sel = st.selectbox("Selecione o Pedido", pedidos, format_func=lambda v: f"Pedido #{v.get_id()} | Total: R$ {v.get_total():.2f} | Status: {v.get_status()}")
            e_sel = st.selectbox("Selecione o Entregador", entregadores, format_func=lambda e: f"{e.get_nome()} ({e.get_veiculo()})")
            if st.button("Atribuir Entrega e Enviar Pedido"):
                try:
                    View.distribuir_entrega(p_sel.get_id(), e_sel.get_id())
                    st.success(f"Pedido #{p_sel.get_id()} enviado com {e_sel.get_nome()}!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    elif menu == "Listar Vendas":
        st.header("📋 Relatório de Vendas e Situação de Entrega")
        vendas = View.admin_listar_vendas()
        if not vendas:
            st.info("Nenhuma venda realizada ainda.")
        else:
            dados = []
            for v in vendas:
                cli = View.cliente_listar_id(v.get_id_cliente())
                ent = View.entregador_listar_id(v.get_id_entregador()) if v.get_id_entregador() else None
                dados.append({
                    "Pedido #": v.get_id(),
                    "Data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "Cliente": cli.get_nome() if cli else "-",
                    "Total (R$)": f"R$ {v.get_total():.2f}",
                    "Situação": v.get_status(),
                    "Entregador": ent.get_nome() if ent else "Não atribuído"
                })
            st.table(dados)


def tela_cliente():
    user = st.session_state["usuario"]
    st.sidebar.title(f"Cliente: {user['nome']}")
    menu = st.sidebar.radio("Menu Cliente", [
        "Listar Produtos",
        "Visualizar Carrinho",
        "Minhas Compras",
        "Visualizar Perfil",
        "Sair do Sistema"
    ])

    if menu == "Sair do Sistema":
        del st.session_state["usuario"]
        st.rerun()

    elif menu == "Listar Produtos":
        st.header("🛍️ Catálogo de Produtos")
        cats = View.categoria_listar()
        opcoes_cat = ["Todas"] + [c.get_descricao() for c in cats]
        filtro_cat = st.selectbox("Filtrar por Categoria", opcoes_cat)

        prods = View.produto_listar()
        for p in prods:
            cat = View.categoria_listar_id(p.get_id_categoria())
            nome_cat = cat.get_descricao() if cat else "Sem categoria"
            if filtro_cat != "Todas" and nome_cat != filtro_cat:
                continue

            col1, col2, col3 = st.columns([1, 3, 2])
            with col1:
                exibir_imagem_produto(p.get_imagem(), 120)
            with col2:
                st.subheader(p.get_descricao())
                st.caption(f"Categoria: {nome_cat}")
                st.markdown(f"**Preço:** R$ {p.get_preco():.2f} | **Estoque:** {p.get_estoque()}")
            with col3:
                if p.get_estoque() > 0:
                    qtd = st.number_input("Qtd", min_value=1, max_value=p.get_estoque(), value=1, key=f"qtd_{p.get_id()}")
                    if st.button("Adicionar ao Carrinho", key=f"add_{p.get_id()}"):
                        try:
                            View.inserir_produto_carrinho(user["id"], p.get_id(), qtd)
                            st.success("Produto adicionado ao carrinho!")
                        except ValueError as e:
                            st.error(str(e))
                else:
                    st.warning("Esgotado")
            st.divider()

    elif menu == "Visualizar Carrinho":
        st.header("🛒 Meu Carrinho")
        itens = View.carrinho_listar_itens(user["id"])
        if not itens:
            st.info("Seu carrinho está vazio.")
        else:
            total = 0.0
            for item in itens:
                prod = View.produto_listar_id(item.get_id_produto())
                subtotal = item.get_qtd() * item.get_preco()
                total += subtotal

                col1, col2 = st.columns([1, 4])
                with col1:
                    exibir_imagem_produto(prod.get_imagem() if prod else "", 90)
                with col2:
                    st.markdown(f"**{prod.get_descricao() if prod else 'Produto'}**")
                    st.write(f"Quantidade: {item.get_qtd()} | Unitário: R$ {item.get_preco():.2f} | Subtotal: R$ {subtotal:.2f}")
                st.divider()

            st.subheader(f"Total do Carrinho: R$ {total:.2f}")
            if st.button("✅ Comprar o Carrinho"):
                try:
                    View.comprar_carrinho(user["id"])
                    st.success("Compra realizada com sucesso!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    elif menu == "Minhas Compras":
        st.header("📦 Minhas Compras")
        compras = View.cliente_listar_compras(user["id"])
        if not compras:
            st.info("Você ainda não realizou nenhuma compra.")
        else:
            for v in compras:
                ent = View.entregador_listar_id(v.get_id_entregador()) if v.get_id_entregador() else None
                with st.expander(f"Pedido #{v.get_id()} — {v.get_data().strftime('%d/%m/%Y %H:%M')} — Total: R$ {v.get_total():.2f} — [{v.get_status()}]", expanded=True):
                    st.write(f"**Situação da Entrega:** {v.get_status()} | **Entregador:** {ent.get_nome() if ent else 'Aguardando atribuição'}")
                    itens = View.venda_listar_itens(v.get_id())
                    for item in itens:
                        prod = View.produto_listar_id(item.get_id_produto())
                        c1, c2 = st.columns([1, 5])
                        with c1:
                            exibir_imagem_produto(prod.get_imagem() if prod else "", 70)
                        with c2:
                            st.write(f"**{prod.get_descricao() if prod else 'Produto'}** — Qtd: {item.get_qtd()} x R$ {item.get_preco():.2f}")

    elif menu == "Visualizar Perfil":
        st.header("👤 Meu Perfil")
        cli = View.cliente_listar_id(user["id"])
        nome = st.text_input("Nome", value=cli.get_nome())
        email = st.text_input("E-mail", value=cli.get_email())
        senha = st.text_input("Senha", value=cli.get_senha(), type="password")
        if st.button("Salvar Alterações"):
            try:
                View.cliente_atualizar(cli.get_id(), nome, email, senha)
                st.session_state["usuario"]["nome"] = nome
                st.success("Perfil atualizado com sucesso!")
            except ValueError as e:
                st.error(str(e))


def tela_entregador():
    user = st.session_state["usuario"]
    st.sidebar.title(f"Entregador: {user['nome']}")
    menu = st.sidebar.radio("Menu Entregador", [
        "Visualizar Minhas Entregas",
        "Confirmar Entrega",
        "Visualizar Perfil",
        "Sair do Sistema"
    ])

    if menu == "Sair do Sistema":
        del st.session_state["usuario"]
        st.rerun()

    elif menu == "Visualizar Minhas Entregas":
        st.header("🛵 Minhas Entregas")
        entregas = View.entregador_listar_entregas(user["id"])
        if not entregas:
            st.info("Você ainda não possui entregas atribuídas.")
        else:
            dados = []
            for v in entregas:
                cli = View.cliente_listar_id(v.get_id_cliente())
                dados.append({
                    "Pedido #": v.get_id(),
                    "Data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "Cliente": cli.get_nome() if cli else "-",
                    "Total": f"R$ {v.get_total():.2f}",
                    "Situação": v.get_status()
                })
            st.table(dados)

    elif menu == "Confirmar Entrega":
        st.header("✅ Confirmar Entrega de Pedido")
        pendentes = [v for v in View.entregador_listar_entregas(user["id"]) if v.get_status() == "Pedido enviado"]
        if not pendentes:
            st.info("Não há entregas em andamento para confirmar.")
        else:
            p_sel = st.selectbox("Selecione o pedido entregue", pendentes, format_func=lambda v: f"Pedido #{v.get_id()} — Total: R$ {v.get_total():.2f}")
            if st.button("Confirmar Entrega ao Cliente"):
                try:
                    View.confirmar_entrega(p_sel.get_id(), user["id"])
                    st.success(f"Entrega do Pedido #{p_sel.get_id()} confirmada!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

    elif menu == "Visualizar Perfil":
        st.header("👤 Meu Perfil (Entregador)")
        ent = View.entregador_listar_id(user["id"])
        nome = st.text_input("Nome", value=ent.get_nome())
        email = st.text_input("E-mail", value=ent.get_email())
        fone = st.text_input("Telefone", value=ent.get_fone())
        veiculo = st.text_input("Veículo", value=ent.get_veiculo())
        senha = st.text_input("Senha", value=ent.get_senha(), type="password")
        if st.button("Salvar Alterações"):
            try:
                View.entregador_atualizar(ent.get_id(), nome, email, fone, veiculo, senha)
                st.session_state["usuario"]["nome"] = nome
                st.success("Dados atualizados com sucesso!")
            except ValueError as e:
                st.error(str(e))


if "usuario" not in st.session_state:
    tela_visitante()
else:
    perfil = st.session_state["usuario"]["perfil"]
    if perfil == "admin":
        tela_admin()
    elif perfil == "cliente":
        tela_cliente()
    elif perfil == "entregador":
        tela_entregador()