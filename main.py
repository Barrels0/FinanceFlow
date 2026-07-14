import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import hashlib

st.set_page_config(page_title="FinanceFlow", layout="centered")

conexao = sqlite3.connect("transacoes.db", check_same_thread=False)
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON;")

def gerar_hash_senha(senha): #criptografar senhas
    return hashlib.sha256(senha.encode()).hexdigest()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE NOT NULL, -- Adicionado o UNIQUE para validar nomes repetidos!
        senha TEXT NOT NULL 
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS transacoes (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       usuario_id INTEGER NOT NULL,
       descricao TEXT NOT NULL,
       valor REAL NOT NULL,
       tipo TEXT NOT NULL,
       categoria TEXT NOT NULL,
       data TEXT NOT NULL,
       FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
    )
""")
conexao.commit()

if "usuario_logado" not in st.session_state:
    st.session_state["usuario_logado"] = None
if "usuario_id" not in st.session_state:
    st.session_state["usuario_id"] = None

if st.session_state["usuario_logado"] is None:
    st.title("🔐 Acesso ao FinanceFlow")
    st.write("Faça login ou crie sua conta para gerenciar suas finanças.")

    aba_login, aba_cadastro = st.tabs(["Entrar", "Criar conta"])

    with aba_login:
        with st.form("form_login"):
            usuario_login = st.text_input("Usuário")
            senha_login = st.text_input("Senha", type="password")
            btn_entrar = st.form_submit_button("Entrar", use_container_width=True)

            if btn_entrar:
                if usuario_login and senha_login:
                    senha_hash = gerar_hash_senha(senha_login) # Criptografa para comparar
                    cursor.execute("SELECT id, nome FROM usuarios WHERE nome = ? AND senha = ?", (usuario_login, senha_hash))
                    user = cursor.fetchone()

                    if user:
                        st.session_state["usuario_id"] = user[0]
                        st.session_state["usuario_logado"] = user[1]
                        st.success("Login realizado com sucesso")
                        st.rerun()
                    else:
                        st.error("❌ Usuário ou senha incorretos.")
                else:
                    st.warning("⚠️ Preencha todos os campos!")
                    
    with aba_cadastro:
        with st.form("form_cad"):
            new_user = st.text_input("Escolha um nome de usuário")
            new_password = st.text_input("Escolha uma senha", type="password")
            btn_criar = st.form_submit_button("Criar Conta", use_container_width=True)

            if btn_criar:
                if new_password and new_user:
                    try:
                        senha_hash = gerar_hash_senha(new_password) # Criptografa antes de salvar
                        cursor.execute("INSERT INTO usuarios (nome, senha) VALUES (?, ?)", (new_user, senha_hash))
                        conexao.commit()
                        st.success("✅ Conta criada com sucesso! Vá na aba 'Entrar' e faça login.")
                    except sqlite3.IntegrityError:
                        st.error("❌ Esse nome de usuário já existe, escolha outro.")
                else:
                    st.warning("⚠️ Preencha todos os campos!")
else:
    col_titulo, col_sair = st.columns([3, 1])
    with col_titulo:
        st.title(f"💰 FinanceFlow - {st.session_state['usuario_logado']}")
    with col_sair:
        st.write("")
        if st.button("🚪 Sair", use_container_width=True):
            st.session_state["usuario_logado"] = None
            st.session_state["usuario_id"] = None
            st.rerun()

    st.divider()
    
    # --- FORMULÁRIO DE ENTRADA ---
    if st.session_state["usuario_id"] is not None and st.session_state["usuario_logado"] is not None:
        with st.form("form_new"):
            descricao = st.text_input("Descrição do Gasto/Ganho")
            valor = st.number_input("Valor (R$)", min_value=0.0, format="%.2f") 
            tipo = st.selectbox("Tipo", ["Despesa", "Receita"])
            categoria = st.selectbox("Categoria", ["Alimentação", "Moradia", "Salário", "Lazer", "Investimentos"])
            data = st.date_input("Data") 

            envio = st.form_submit_button("Salvar transação", use_container_width=True)
            
            if envio:
                if descricao and valor > 0:
                    cursor.execute("""
                        INSERT INTO transacoes (usuario_id, descricao, valor, tipo, categoria, data) 
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (st.session_state["usuario_id"], descricao, valor, tipo, categoria, str(data)))
                    conexao.commit()
                    st.rerun()
                else:
                    st.warning("⚠️ Preencha a descrição e digite um valor maior que zero!")

        st.divider()
        with st.expander("Atualizar informação registrada"):
            id = st.number_input("Digite o ID do registro que você deseja atualizar:")
            opcao = st.selectbox(
                "Escolha o que você deseja alterar:",
                ["Descrição", "valor", "tipo", "categoria","data"]
            )
            if opcao == 'Descrição':
                opcao = 'descricao'

            if opcao == 'descricao':
                resposta = st.text_input("Descrição do Gasto/Ganho")
            elif opcao == 'valor':
                resposta = st.number_input("Valor (R$)", min_value=0.0, format="%.2f")
            elif opcao == 'tipo':
                resposta = st.selectbox("Tipo", ["Despesa", "Receita"])
            elif opcao == 'categoria':
                resposta = st.selectbox("Categoria", ["Alimentação", "Moradia", "Salário", "Lazer", "Investimentos"])
            else:
                resposta = st.date_input("Data")
            confirm = st.button("Salvar alteração", use_container_width=True)

            if confirm:
                cursor.execute(f"UPDATE transacoes SET {opcao} = ? WHERE id = ?",(resposta,id,))
                conexao.commit()
                st.rerun()
            
        st.divider()
        with st.expander("Deletar informação"):
            id = st.number_input("Digite o ID do registro que você deseja excluir:")
            delet = st.button("Deletar transação", use_container_width=True) #o streamlit não permite 2 botões com a mesma label
            if delet:
                cursor.execute("DELETE FROM transacoes WHERE id=?",(id,))
                conexao.commit()
                st.rerun()

        st.divider()

        query = "SELECT * FROM transacoes WHERE usuario_id = ?"
        df = pd.read_sql_query(query, conexao, params=(st.session_state["usuario_id"],))

        col1, col2, col3 = st.columns(3)

        if not df.empty:
            total_receitas = df[df['tipo'] == 'Receita']['valor'].sum()
            total_despesas = df[df['tipo'] == 'Despesa']['valor'].sum()
            saldo = total_receitas - total_despesas

            col1.metric("🟢 Total Receitas", f"R$ {total_receitas:,.2f}")
            col2.metric("🔴 Total Despesas", f"R$ {total_despesas:,.2f}")
            col3.metric("💰 Saldo Atual", f"R$ {saldo:,.2f}", delta=f"{saldo:,.2f}")

            st.divider()

            df_despesas = df[df['tipo'] == 'Despesa']

            if not df_despesas.empty:
                fig = px.pie(df_despesas, values='valor', names='categoria', title='📊 Divisão de Gastos por Categoria')
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("ℹ️ Nenhuma despesa cadastrada para gerar o gráfico.")
                
            st.subheader("📋 Histórico de Transações")
            st.dataframe(df[["id","descricao", "valor", "tipo", "categoria", "data"]], use_container_width=True, hide_index=True)

        else:
            col1.metric("🟢 Total Receitas", "R$ 0,00")
            col2.metric("🔴 Total Despesas", "R$ 0,00")
            col3.metric("💰 Saldo Atual", "R$ 0,00")
            st.info("👆 Nenhuma movimentação cadastrada. Use o formulário acima para começar!")
    else:
        st.info("Enquanto não houver um login não será possível acessar as demais funcionalidades!")