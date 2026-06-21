from banco import criar_tabelas
from fazendas import *
from produtos import *

criar_tabelas()

    

def criar_banco():
    conn, cursor = conectar()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        preco REAL,
        quantidade INTEGER,
        fazenda_id INTEGER
    )
    """)


    conn.commit()
    conn.close()

    print("Banco criado com sucesso!")


def cadastrar():
    pass

def listar():
    pass

def excluir():
    pass

def editar_produto():
    pass

def relatorio_ia():
    pass


def sugestao_preco():
    conn, cursor = conectar()

    cursor.execute("SELECT nome, preco, quantidade FROM produtos")
    produtos = cursor.fetchall()

    print("\n===== 💰 SUGESTÃO DE PREÇOS IA =====\n")

    for p in produtos:
        nome = p[0]
        preco = p[1]
        qtd = p[2]

        if qtd <= 5:
            margem = 1.50
        elif qtd >= 50:
            margem = 1.10
        else:
            margem = 1.30

        preco_sugerido = round(preco * margem, 2)

        print(f"{nome} | Atual: R${preco} | Sugerido: R${preco_sugerido}")

    conn.close()


criar_banco()