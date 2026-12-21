# Painel de Acuracidade de Estoque e Divergências de Inventário

Projeto prático de Análise de Dados aplicada à Logística, desenvolvido para simular o controle de inventário de um almoxarifado, identificar gargalos operacionais por endereço e mensurar o impacto financeiro das divergências entre saldo sistêmico e físico.

![Dashboard de Acuracidade de Estoque](dashboard_acuracidade.png)

## 🎯 Problema de Negócio
Divergências entre o estoque registrado no ERP e o estoque físico geram rupturas, atrasos na expedição e perdas financeiras diretas. O objetivo deste projeto foi estruturar uma base de dados relacional, tratar as regras de negócio via SQL e construir um painel executivo no Power BI para apoiar ações corretivas no galpão.

## 🛠️ Ferramentas e Tecnologias
* **Python:** Geração da base simulada (`produtos.csv` e `contagens.csv`) e automação do pipeline com `sqlite3`.
* **SQL (SQLite):** Cruzamento das tabelas (`JOIN`), cálculo de divergências em quantidade e valor, classificação de status (`Acurado`, `Falta`, `Sobra`) e criação de flag de acuracidade.
* **Power BI (Power Query & DAX):** Tratamento de tipos/localidade, criação de medidas dinâmicas e construção do dashboard interativo.

## 📊 Principais Métricas e Insights (500 contagens analisadas)
* **Acuracidade Geral:** `84,6%` (423 contagens acuradas e 77 itens com divergência).
* **Distribuição dos Erros:** `11,4%` de faltas (57 ocorrências) e `4,0%` de sobras (20 ocorrências).
* **Impacto Financeiro:** Divergência líquida de `-R$ 36,24 mil`, com **perda real por falta** de `-R$ 43,98 mil` (isolada das sobras para evitar mascaramento do prejuízo).
* **Principal Gargalo Operacional:** A **Rua C** apresentou apenas `69,2%` de acuracidade, muito abaixo das demais ruas (`86,7%` a `90,5%`), indicando necessidade imediata de auditoria de endereçamento e revisão de processos nesse corredor.

## 💻 Tratamento em SQL
```sql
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