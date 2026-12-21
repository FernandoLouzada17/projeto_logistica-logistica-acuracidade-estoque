import sqlite3
import csv

# 1. Cria o banco de dados SQLite na pasta
conn = sqlite3.connect("logistica.db")
cursor = conn.cursor()

# 2. Cria as tabelas e carrega os CSVs
cursor.execute("DROP TABLE IF EXISTS produtos")
cursor.execute("""
    CREATE TABLE produtos (
        id_sku TEXT,
        descricao TEXT,
        categoria TEXT,
        custo_unitario REAL
    )
""")

with open("produtos.csv", "r", encoding="utf-8") as f:
    leitor = csv.DictReader(f)
    cursor.executemany(
        "INSERT INTO produtos VALUES (:id_sku, :descricao, :categoria, :custo_unitario)",
        leitor
    )

cursor.execute("DROP TABLE IF EXISTS contagens")
cursor.execute("""
    CREATE TABLE contagens (
        id_contagem INTEGER,
        data_contagem TEXT,
        id_sku TEXT,
        endereco_rua TEXT,
        qtd_sistema INTEGER,
        qtd_fisica INTEGER
    )
""")

with open("contagens.csv", "r", encoding="utf-8") as f:
    leitor = csv.DictReader(f)
    cursor.executemany(
        "INSERT INTO contagens VALUES (:id_contagem, :data_contagem, :id_sku, :endereco_rua, :qtd_sistema, :qtd_fisica)",
        leitor
    )

conn.commit()

# 3. Roda a consulta SQL de tratamento
query = """
SELECT 
    c.id_contagem,
    c.data_contagem,
    c.endereco_rua,
    p.id_sku,
    p.descricao,
    p.categoria,
    p.custo_unitario,
    c.qtd_sistema,
    c.qtd_fisica,
    (c.qtd_fisica - c.qtd_sistema) AS divergencia_qtd,
    ROUND((c.qtd_fisica - c.qtd_sistema) * p.custo_unitario, 2) AS divergencia_valor,
    CASE 
        WHEN c.qtd_fisica = c.qtd_sistema THEN 'Acurado'
        WHEN c.qtd_fisica < c.qtd_sistema THEN 'Falta'
        ELSE 'Sobra'
    END AS status_contagem,
    CASE 
        WHEN c.qtd_fisica = c.qtd_sistema THEN 1 
        ELSE 0 
    END AS flag_acurado
FROM contagens c
JOIN produtos p ON c.id_sku = p.id_sku;
"""

cursor.execute(query)
linhas = cursor.fetchall()
colunas = [desc[0] for desc in cursor.description]

# 4. Exporta o resultado pronto para o Power BI
with open("base_acuracidade_bi.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(colunas)
    writer.writerows(linhas)

conn.close()
print(f"Sucesso! Arquivo base_acuracidade_bi.csv gerado com {len(linhas)} linhas.")