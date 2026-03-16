# 🛒 API de PDV e Checkout de Supermercado com Análise de Dados

Este projeto é um **Sistema de Ponto de Venda (PDV)** desenvolvido em **Python**, utilizando **FastAPI** para construção de APIs REST, **SQLite** para persistência de dados e **Pandas** junto com **Matplotlib** para **análise e visualização de dados de vendas**.

O sistema permite o gerenciamento completo de:

* Produtos
* Clientes
* Funcionários
* Caixas
* Vendas

Além disso, inclui um módulo de **análise de dados** que transforma os dados operacionais do sistema em **insights estratégicos por meio de gráficos e métricas de desempenho**.

---

# 🚀 Funcionalidades

## 📦 Gestão de Produtos

* Cadastro de produtos
* Consulta de produtos por **SKU**
* Atualização de informações do produto
* Controle de estoque
* Identificação de produtos ativos/inativos

---

## 👥 Gestão de Clientes

* Cadastro de clientes
* Consulta de dados dos clientes
* Armazenamento de informações básicas de contato

---

## 👨‍💼 Gestão de Funcionários

* Cadastro de funcionários
* Associação de vendas aos operadores responsáveis
* Controle de usuários do sistema

---

## 💰 Sistema de Vendas

* Registro de vendas
* Associação de vendas com cliente e funcionário
* Controle de caixas
* Histórico completo de transações
* Atualização automática de estoque

---

# 📊 Análise de Dados

O projeto inclui um módulo de **análise de dados** que acessa diretamente o banco `.db` para gerar **relatórios e visualizações gráficas**.

As análises implementadas incluem:

* Produtos mais vendidos
* Faturamento total
* Faturamento por produto
* Evolução das vendas ao longo do tempo
* Visualização do estoque atual
* Identificação de produtos com estoque baixo
* Cálculo do **ticket médio de vendas**

Essas análises permitem transformar os dados operacionais do sistema em **informações úteis para tomada de decisão no negócio**.

---

# 🛠 Tecnologias Utilizadas

* Python
* FastAPI
* SQLite
* Pandas
* Matplotlib

---

# 📁 Estrutura do Projeto

Exemplo simplificado da estrutura do projeto:

```
projeto-pdv
│
├── app
│   ├── database.db
│   │
│   ├── routers
│   │   ├── produtos_router.py
│   │   ├── clientes_router.py
│   │   └── vendas_router.py
│   │
│   ├── schemas
│   ├── models
│   ├── analise_vendas.py
│   └── services
│
└── README.md
```

---

# ⚙️ Como Executar o Projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/projeto-pdv.git
```

---

### 2️⃣ Criar ambiente virtual

```bash
python -m venv venv
```

Ativar o ambiente:

**Garanta que seu ambiente está liberado para ambiente virtual**

```bash
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

---

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Iniciar a API

Execute o servidor usando **Uvicorn**:

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

```
http://127.0.0.1:8000
```

Documentação automática:

```
http://127.0.0.1:8000/docs
```

---

# 🎯 Objetivo do Projeto

Este projeto foi desenvolvido com o objetivo de:

* Praticar **desenvolvimento de APIs REST**
* Trabalhar com **bancos de dados relacionais**
* Aplicar **análise de dados em Python**
* Construir um sistema que simule um **ambiente real de vendas de supermercado**
* Integrar **backend + análise de dados no mesmo projeto**
