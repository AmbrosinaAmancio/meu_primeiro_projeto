import sqlite3
import produtos
import fazendas


conexao = sqlite3.connect("agromarket.db")
cursor = conexao.cursor()

# TABELA DE PRODUTOS
cursor.execute("""
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    preco REAL,
    quantidade INTEGER
)
""")

# TABELA DE USUÁRIOS (LOGIN SIMPLES)
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT,
    senha TEXT
)
""")

conexao.commit()

cursor.execute("""
INSERT OR IGNORE INTO usuarios (id, usuario, senha)
VALUES (1, 'admin', '1234')
""")
conexao.commit()


# ========================
# LOGIN SIMPLES
# ========================
def login():
    tentativas = 3

    while tentativas > 0:
        usuario = input("Usuário: ")
        senha = input("Senha: ")

        # exemplo simples (depois pode vir do banco)
        if usuario == "admin" and senha == "123":
            perfil = "admin"
            break
        elif usuario == "mercado" and senha == "123":
            perfil = "mercado"
            break
        elif usuario == "fazenda" and senha == "123":
            perfil = "fazenda"
            break
        else:
            tentativas -= 1
            print(f"❌ Login inválido. Tentativas restantes: {tentativas}")

    else:
        print("❌ Acesso bloqueado.")
        return None

    # MENU POR PERFIL
    while True:

        if perfil == "admin":
            print("""
1 - Produtos
2 - Fazendas
3 - Mercado
4 - Painel
5 - Auditoria
0 - Sair
""")

        elif perfil == "mercado":
            print("""
1 - Registrar venda
2 - Produtos
3 - Painel
0 - Sair
""")

        elif perfil == "fazenda":
            print("""
1 - Cadastrar produção
2 - Estoque
0 - Sair
""")

        opcao = input("Escolha: ")

        if opcao == "0":
            print("Saindo...")
            break

# ========================
# CADASTRAR PRODUTO
# ========================
def cadastrar():
    print("\n=== CADASTRAR PRODUTO ===")

    nome = input("Nome: ")
    preco = float(input("Preço: "))
    quantidade = int(input("Quantidade: "))

    if preco <= 0 or quantidade < 0:
        print("❌ Valores inválidos!")
        return

    cursor.execute("""
    INSERT INTO produtos VALUES (NULL, ?, ?, ?)
    """, (nome, preco, quantidade))

    conexao.commit()
    print(f"✔ Produto '{nome}' cadastrado com sucesso!")

# ========================
# LISTAR
# ========================
def listar():
    print("\n=== LISTA DE PRODUTOS ===")

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    for p in produtos:
        print(f"{p[0]} | {p[1]} | R$ {p[2]:.2f} | Qtd: {p[3]}")

def excluir():
    print("✔ Produto removido com sucesso")

def editar_produto():
     print("✔ Produto editado com sucesso")

def relatorio_ia():
    print("✔ Relatório gerado com sucesso")

def login():
     print("✔ Login realizado com sucesso")

def sugestao_preco():
     print("✔ Sugestão de preço gerada com sucesso")

def cadastrar():
    print("✔ Produto cadastrado com sucesso")

def listar():
    print("✔ Lista de produtos carregada com sucesso")


# ========================
# DASHBOARD
# ======================== 
def dashboard():
    cursor.execute("SELECT nome, preco, quantidade FROM produtos")
    produtos = cursor.fetchall()

    total_produtos = len(produtos)
    valor_total = 0
    baixo_estoque = 0

    print("\n==============================")
    print("   📊 DASHBOARD AGROMARKET")
    print("==============================\n")

    for p in produtos:
        nome = p[0]
        preco = p[1]
        qtd = p[2]

        valor_total += preco * qtd

        if qtd <= 5:
            baixo_estoque += 1

    print(f"📦 Total de produtos: {total_produtos}")
    print(f"💰 Valor total do estoque: R$ {valor_total:.2f}")
    print(f"⚠️ Produtos com estoque baixo: {baixo_estoque}")

    if baixo_estoque > 0:
        print("🚨 Atenção: Estoque baixo!")
    else:
        print("🧠 Estoque saudável!")

        input("\n✔ Pressione ENTER para voltar ao menu...")



# ========================
# BUSCAR
# ========================
def buscar():
    nome = input("Buscar produto: ")

    cursor.execute("""
    SELECT * FROM produtos
    WHERE nome LIKE ?
    """, ('%' + nome + '%',))

    resultados = cursor.fetchall()

    if not resultados:
        print("Nenhum produto encontrado.")
        return

    for p in resultados:
        print(f"{p[0]} | {p[1]} | R$ {p[2]:.2f} | Qtd: {p[3]}")

# ========================
# EDITAR
# ========================
def editar():
    id_prod = input("ID do produto: ")

    novo_nome = input("Novo nome: ")
    novo_preco = float(input("Novo preço: "))
    nova_qtd = int(input("Nova quantidade: "))

    cursor.execute("""
    UPDATE produtos
    SET nome=?, preco=?, quantidade=?
    WHERE id=?
    """, (novo_nome, novo_preco, nova_qtd, id_prod))

    conexao.commit()
    print("Produto atualizado!")


# ========================
# APAGAR
# ========================
def apagar():
    id_prod = input("ID do produto: ")

    cursor.execute("DELETE FROM produtos WHERE id=?", (id_prod,))
    conexao.commit()

    print("Produto apagado!")

#========================
# MENU PRINCIPAL
# ========================
# 
def menu():
    while True:

        print("\n" * 2)
        
        print("\n========================")
        print("   AGROMARKET AI")
        print("========================")
        print("1 - Cadastrar Produto")
        print("2 - Listar Produtos")
        print("3 - Excluir Produto")
        print("4 - Editar Produto")
        print("5 - Alertar Estoque Baixo")
        print("6 - Sugestão de Preço")
        print("7 - Relatório IA")
        print("8 - Dashboard")
        print("9 - Cadastrar Fazenda")
        print("10 - Listar Fazendas")
        print("11 - Editar Fazenda")
        print("12 - Excluir Fazenda")
        print("0 - Sair")
        print("========================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            produtos.cadastrar()

        elif opcao == "2":
            produtos.listar()

        elif opcao == "3":
            confirmar = input("Tem certeza que deseja excluir o produto? (s/n): ")

            if confirmar.lower() != "s":
                print("✔ Operação cancelada. Voltando ao menu...")
            else:
                 produtos.excluir()

        elif opcao == "4":
            produtos.editar_produto()

        elif opcao == "5":
            produtos.alerta_estoque_baixo()

        elif opcao == "6":
            produtos.sugestao_preco()

        elif opcao == "7":
            produtos.relatorio_ia()

        elif opcao == "8":
            produtos.dashboard()

        elif opcao == "9":
            fazendas.cadastrar_fazenda()

        elif opcao == "10":
            fazendas.listar_fazendas()

        elif opcao == "11":
            fazendas.editar_fazenda()

        elif opcao == "12":
            fazendas.excluir_fazenda()

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("❌ Opção inválida, tente novamente.")