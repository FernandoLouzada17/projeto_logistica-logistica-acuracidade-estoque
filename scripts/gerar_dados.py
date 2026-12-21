import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# 1. Gerar tabela de produtos (50 SKUs)
categorias = {
    "Elétrica": (15.0, 180.0),
    "Hidráulica": (8.0, 95.0),
    "Ferramentas": (25.0, 350.0),
    "EPI": (5.0, 120.0),
    "Fixação": (2.0, 45.0)
}

produtos = []
for i in range(1, 51):
    cat = random.choice(list(categorias.keys()))
    min_p, max_p = categorias[cat]
    produtos.append({
        "id_sku": f"SKU-{i:03d}",
        "descricao": f"Item {cat} {i:02d}",
        "categoria": cat,
        "custo_unitario": round(random.uniform(min_p, max_p), 2)
    })

with open("produtos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id_sku", "descricao", "categoria", "custo_unitario"])
    writer.writeheader()
    writer.writerows(produtos)

# 2. Gerar tabela de contagens (500 registros nos últimos 90 dias)
ruas = ["Rua A", "Rua B", "Rua C", "Rua D", "Rua E"]
data_inicial = datetime(2026, 9, 20)
contagens = []

for i in range(1, 501):
    prod = random.choice(produtos)
    rua = random.choice(ruas)
    data = data_inicial + timedelta(days=random.randint(0, 90))
    qtd_sistema = random.randint(10, 200)
    
    # Rua C tem maior taxa de erro (35%) para gerar insight no painel
    chance_erro = 0.35 if rua == "Rua C" else 0.12
    
    if random.random() < chance_erro:
        # 70% dos erros são faltas, 30% são sobras
        variacao = -random.randint(1, 15) if random.random() < 0.7 else random.randint(1, 10)
        qtd_fisica = max(0, qtd_sistema + variacao)
    else:
        qtd_fisica = qtd_sistema

    contagens.append({
        "id_contagem": i,
        "data_contagem": data.strftime("%Y-%m-%d"),
        "id_sku": prod["id_sku"],
        "endereco_rua": rua,
        "qtd_sistema": qtd_sistema,
        "qtd_fisica": qtd_fisica
    })

with open("contagens.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id_contagem", "data_contagem", "id_sku", "endereco_rua", "qtd_sistema", "qtd_fisica"])
    writer.writeheader()
    writer.writerows(contagens)

print("Arquivos produtos.csv e contagens.csv gerados com sucesso!")