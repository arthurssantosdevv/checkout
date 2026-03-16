import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("database.db")

produtos = pd.read_sql_query("SELECT * FROM produtos", conn)
vendas = pd.read_sql_query("SELECT * FROM vendas", conn)

vendas["data_venda"] = pd.to_datetime(vendas["data_venda"])

faturamento_total = vendas["total"].sum()
print("Faturamento total:", faturamento_total)

produtos_vendidos = vendas.groupby("produto")["quantidade"].sum()

print("\nProdutos mais vendidos:")
print(produtos_vendidos)

plt.figure()
plt.bar(produtos_vendidos.index, produtos_vendidos.values)

plt.title("Produtos mais vendidos")
plt.xlabel("Produto")
plt.ylabel("Quantidade vendida")

plt.xticks(rotation=45)

plt.show()

# ================================
# 3. Faturamento por produto
# ================================

faturamento_produto = vendas.groupby("produto")["total"].sum()

plt.figure()
plt.bar(faturamento_produto.index, faturamento_produto.values)

plt.title("Faturamento por Produto")
plt.xlabel("Produto")
plt.ylabel("Faturamento")

plt.xticks(rotation=45)

plt.show()

# ================================
# 4. Estoque atual
# ================================

plt.figure()
plt.bar(produtos["nome"], produtos["estoque"])

plt.title("Estoque Atual")
plt.xlabel("Produto")
plt.ylabel("Quantidade em Estoque")

plt.xticks(rotation=45)

plt.show()

# ================================
# 5. Vendas ao longo do tempo
# ================================

vendas_por_data = vendas.groupby("data_venda")["total"].sum()

plt.figure()
plt.plot(vendas_por_data.index, vendas_por_data.values)

plt.title("Faturamento ao longo do tempo")
plt.xlabel("Data")
plt.ylabel("Faturamento")

plt.xticks(rotation=45)

plt.show()