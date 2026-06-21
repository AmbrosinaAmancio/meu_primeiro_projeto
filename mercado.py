from banco import conectar
from datetime import datetime
import pytz


def formatar_moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def registrar_logs(mensagem):
    print(f"LOG: {mensagem}")


def criar_tabelas():
    conn, cursor = conectar()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS auditoria (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        acao TEXT,
        tabela TEXT,
        registro_id INTEGER,
        data_hora TEXT
    )
    """)

    cursor.execute("""
       CREATE TABLE IF NOT EXISTS usuarios (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       usuario TEXT NOT NULL,
       senha TEXT NOT NULL,
       perfil TEXT NOT NULL
    )
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO usuarios (id, usuario, senha, perfil)
    VALUES (1, 'admin', '1234', 'admin')
    """)

    conn.commit()
    conn.close()

  
def registrar_venda():
    conn, cursor = conectar()

    print("\n📦 PRODUTOS DISPONÍVEIS:")

    cursor.execute("""
        SELECT id, nome, preco, quantidade
        FROM produtos
    """)
    produtos = cursor.fetchall()

    for p in produtos:
        print(f"ID: {p[0]} | Produto: {p[1]} | Preço: R$ {p[2]:.2f} | Estoque: {p[3]}")

    try:
        produto_id = int(input("\nDigite o ID do produto: "))
    except:
        print("❌ ID inválido!")
        conn.close()
        return

    cursor.execute("SELECT nome, preco, quantidade FROM produtos WHERE id = ?", (produto_id,))
    produto = cursor.fetchone()

    if not produto:
        print("❌ Produto não encontrado!")
        conn.close()
        return

    nome = produto[0]
    preco = produto[1]
    estoque_atual = produto[2]

    quantidade_vendida = int(input("Quantidade: "))

    if quantidade_vendida <= 0:
        print("❌ Quantidade inválida!")
        conn.close()
        return

    if quantidade_vendida > estoque_atual:
        print("❌ Estoque insuficiente!")
        conn.close()
        return

    cursor.execute("""
        UPDATE produtos
        SET quantidade = quantidade - ?
        WHERE id = ?
    """, (quantidade_vendida, produto_id))

    brasil = pytz.timezone('America/Sao_Paulo')
    data_venda = datetime.now(brasil).strftime('%Y-%m-%d %H:%M:%S')

    cursor.execute("""
        INSERT INTO vendas
        (produto_id, quantidade, preco_venda, data_venda)
        VALUES (?, ?, ?, ?)
    """, (produto_id, quantidade_vendida, preco, data_venda))

    conn.commit()

    print("\n✅ Venda registrada com sucesso!")
    print(f"Produto: {nome}")
    print(f"Quantidade: {quantidade_vendida}")
    print(f"Total: R$ {preco * quantidade_vendida:.2f}")

    conn.close()
    cursor.execute("""
        UPDATE produtos
        SET nome = 'produto teste'
        WHERE nome = '2'
    """)

    conn.commit()

    print("\n✅ Venda registrada com sucesso!")
    print(f"Produto: {nome}")
    print(f"Quantidade: {quantidade_vendida}")
    print(f"Total: R$ {preco * quantidade_vendida:.2f}")

    conn.close()


def produto_mais_vendido():
    conn, cursor = conectar()

    cursor.execute("""
        SELECT p.nome, SUM(v.quantidade) as total_vendido
        FROM vendas v
        JOIN produtos p ON p.id = v.produto_id
        GROUP BY p.nome
        ORDER BY total_vendido DESC
        LIMIT 1
    """)

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        print(f"🏆 Produto mais vendido: {resultado[0]} ({resultado[1]} unidades)")
    else:
        print("❌ Nenhuma venda registrada.")

def alertar_estoque_baixo():
    conn, cursor = conectar()

    print("⚠️ Verificando estoque baixo...")

    cursor.execute("""
        SELECT nome, quantidade
        FROM produtos
        WHERE quantidade <= 2 AND quantidade > 0
    """)

    produtos = cursor.fetchall()

    print("\n⚠ ESTOQUE BAIXO:")

    if not produtos:
        print("Tudo ok 👍 nenhum produto com estoque baixo.")
    else:
        for item in produtos:
            nome = item[0]
            quantidade = item[1]
            print(f"- {nome} | {quantidade} unidades")

    conn.close()
       

def ver_auditoria():
    conn, cursor = conectar()

    cursor.execute("""
        SELECT acao, tabela, registro_id, data_hora
        FROM auditoria
        ORDER BY id DESC
        LIMIT 50
    """)

    logs = cursor.fetchall()

    print("\n📜 ===== AUDITORIA DO SISTEMA =====")

    if not logs:
        print("Nenhuma ação registrada.")
    else:
        for l in logs:
            print(f"{l[3]} | {l[0]} | {l[1]} | ID: {l[2]}")

    conn.close()    


def registrar_log(acao, tabela, registro_id):
    conn, cursor = conectar()

    from datetime import datetime
    data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO auditoria (acao, tabela, registro_id, data_hora)
        VALUES (?, ?, ?, ?)
    """, (acao, tabela, registro_id, data))

    conn.commit()
    conn.close()

    


def painel_geral():
    conn, cursor = conectar()

    # 1. FATURAMENTO HOJE

    cursor.execute("""
        SELECT SUM(quantidade * preco_venda)
        FROM vendas
        WHERE DATE(data_venda) = DATE('now')
    """)
    faturamento_hoje = cursor.fetchone()[0] or 0

    # 2. FATURAMENTO TOTAL

    cursor.execute("""
        SELECT SUM(quantidade * preco_venda)
        FROM vendas
    """)
    faturamento_total = cursor.fetchone()[0] or 0

   

    # 3. LUCRO

    lucro_estimado = faturamento_total * 0.3

    cursor.execute("""
        SELECT SUM(quantidade * preco_venda)
        FROM vendas
        WHERE DATE(data_venda) = DATE('now', '-1 day')
    """)
    faturamento_ontem = cursor.fetchone()[0] or 0

    # TOTAL PRODUTOS

    cursor.execute("SELECT COUNT(*) FROM produtos")
    total_produtos = cursor.fetchone()[0]

    # TOTAL FAZENDAS

    cursor.execute("SELECT COUNT(*) FROM fazendas")
    total_fazendas = cursor.fetchone()[0]

    # TOTAL VENDAS

    cursor.execute("""
        SELECT COUNT(*)
        FROM vendas
        WHERE DATE(data_venda) = DATE('now')
    """)
    vendas_hoje = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM vendas")
    total_vendas = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM vendas
        WHERE DATE(data_venda) = DATE('now', '-1 day')
    """)
    vendas_ontem = cursor.fetchone()[0] or 0

   

    # TOP produtos

    cursor.execute("""
        SELECT p.nome, SUM(v.quantidade)
        FROM vendas v
        JOIN produtos p ON p.id = v.produto_id
        GROUP BY p.nome
        ORDER BY SUM(v.quantidade) DESC
        LIMIT 3
    """)
    top_produtos = cursor.fetchall()

    # ESTOQUE BAIXO

    cursor.execute("""
        SELECT nome, quantidade
        FROM produtos
        WHERE quantidade <= 2 AND quantidade > 0
    """)
    estoque_baixo = cursor.fetchall()

    if faturamento_ontem > 0:
        crescimento = ((faturamento_hoje - faturamento_ontem) / faturamento_ontem) * 100
    else:
        crescimento = 100 if faturamento_hoje > 0 else 0  

    print("\n📊 ===== PAINEL INTELIGENTE =====")

    print("\n📈 EVOLUÇÃO DO NEGÓCIO:")
    print(f"📅 Vendas ontem: {vendas_ontem}")
    print(f"🧾 Vendas hoje: {vendas_hoje}")
    print(f"📈 Crescimento: {crescimento:.2f}%")
    print(f"💰 Faturamento hoje: {formatar_moeda(faturamento_hoje)}")

    print("\n📦 RESUMO GERAL:")
    print(f"📦 Produtos: {total_produtos}")
    print(f"🌾 Fazendas: {total_fazendas}")
    print(f"🧾 Vendas total: {total_vendas}")

    print("\n💵 FINANCEIRO:")
    print(f"📉 Lucro estimado: {formatar_moeda(lucro_estimado)}")

    print("\n🏆 TOP 3 PRODUTOS:")
    if top_produtos:
        for p in top_produtos:
            print(f"- {p[0]} ({p[1]} vendidos)")
    else:
        print("Sem vendas ainda.")

    print("\n⚠ ESTOQUE BAIXO:")
    if estoque_baixo:

        for e in estoque_baixo:
            print(f"- {e[0]} ({e[1]} unidades)")
    else:
        print("Tudo ok 👍")


    conn.close()