# 💰 FinanceFlow - Gestão Financeira Multi-usuário

<p align="center">
  <a href="https://financelowndnickolas.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/🔴_ACESSAR_PROJETO_ONLINE-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Acessar Projeto Online">
  </a>
</p>

O **FinanceFlow** é uma aplicação web completa de controle financeiro pessoal com arquitetura multi-usuário. Desenvolvido em Python, o sistema permite a criação de contas seguras, o registro de movimentações (receitas e despesas) e gera automaticamente um dashboard executivo com indicadores de performance (KPIs) e gráficos interativos em tempo real.

---

## 🚀 Funcionalidades
* **Autenticação e Segurança:** Sistema de cadastro e login de usuários com criptografia de senhas usando o algoritmo SHA-256 (`hashlib`) e controle de sessão dinâmico via `session_state`.
* **Isolamento de Dados (Multi-tenancy):** Modelagem relacional em banco de dados que vincula as transações financeiras exclusivamente ao ID do usuário logado, garantindo total privacidade e separação de dados.
* **Dashboard Executivo:** Cartões de indicadores em tempo real exibindo Total de Receitas, Total de Despesas e Saldo Atual com feedback visual dinâmico (setas de saldo positivo/negativo).
* **Visualização Interativa:** Gráficos dinâmicos gerados através da biblioteca **Plotly**, permitindo a análise visual imediata da divisão de despesas por categoria.
* **UI/UX Otimizada:** Interface limpa estruturada com abas (`st.tabs`), formulários agrupados para evitar recargas desnecessárias da página (`st.form`) e tabelas analíticas organizadas.

## 🛠️ Tecnologias Utilizadas
| Tecnologia | Função |
| :--- | :--- |
| **Python** | Lógica de programação, regras de negócio e backend |
| **Streamlit** | Construção da interface gráfica (UI), roteamento e gestão de estado |
| **SQLite3** | Banco de dados relacional com aplicação de chaves estrangeiras (`FOREIGN KEY`) |
| **Pandas** | Consulta, manipulação e agregação otimizada dos dados em DataFrames |
| **Plotly Express** | Renderização dos gráficos interativos de análise financeira |
| **Hashlib** | Criptografia nativa para proteção de dados sensíveis |

## 💡 Competências em Destaque no Portfólio
Este projeto comprova a capacidade de estruturar software com maturidade técnica, indo muito além de scripts básicos:
* **Engenharia de Banco de Dados:** Modelagem de relacionamentos (`1:N`), ativação de integridade relacional (`PRAGMA foreign_keys = ON`) e tratamento de exceções de exclusividade (`UNIQUE`).
* **Segurança da Informação:** Compreensão e aplicação de boas práticas de segurança, garantindo que senhas jamais sejam armazenadas em texto puro no banco de dados.
* **Gestão de Estado em Aplicações Web:** Domínio da persistência de memória em sistemas web stateless para manter o usuário logado durante a navegação.
* **Business Intelligence & Front-end:** Capacidade de extrair dados brutos de tabelas SQL e transformá-los em painéis visuais intuitivos para tomadores de decisão.