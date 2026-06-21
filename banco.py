import sqlite3

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "agromarket.db")

def conectar():
    existe = os.path.exists(DB_PATH)

    if not existe:
        print("🆕 Criando novo banco de dados...")

    print("📁 BANCO EM USO:", DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    return conn, cursor

def registrar_venda():
    conn, cursor = conectar()

    cursor.execute("""
        SELECT id, nome, preco, quantidade
        FROM produtos
        WHERE quantidade > 0
    """)

    produtos = cursor.fetchall()

    if not produtos:
        print("❌ Nenhum produto disponível para venda.")
        conn.close()
        return

    print("\n📦 PRODUTOS DISPONÍVEIS:")

    for p in produtos:
        print(
            f"ID: {p[0]} | "
            f"Produto: {p[1]} | "
            f"Preço: R$ {p[2]:.2f} | "
            f"Estoque: {p[3]}"
        )

    try:
        produto_id = int(input("\nDigite o ID do produto: "))
        quantidade_vendida = int(input("Quantidade vendida: "))
    except ValueError:
        print("❌ Valor inválido.")
        conn.close()
        return

    cursor.execute("""
        SELECT nome, preco, quantidade
        FROM produtos
        WHERE id = ?
    """, (produto_id,))

    produto = cursor.fetchone()

    if not produto:
        print("❌ Produto não encontrado.")
        conn.close()
        return

    nome, preco, estoque = produto

    if quantidade_vendida > estoque:
        print("❌ Estoque insuficiente.")
        conn.close()
        return

    cursor.execute("""
        INSERT INTO vendas
        (produto_id, quantidade, preco_venda, data_venda)
        VALUES (?, ?, ?, datetime('now'))
    """, (produto_id, quantidade_vendida, preco))

    cursor.execute("""
        UPDATE produtos
        SET quantidade = quantidade - ?
        WHERE id = ?
    """, (quantidade_vendida, produto_id))

    conn.commit()

    print("\n✅ Venda registrada com sucesso!")
    print(f"Produto: {nome}")
    print(f"Quantidade: {quantidade_vendida}")
    print(f"Total: R$ {preco * quantidade_vendida:.2f}")

    conn.close()