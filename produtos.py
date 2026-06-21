from banco import conectar
import fazendas 

def cadastrar():
    conn, cursor = conectar()

    nome = input("Nome: ").strip()

    if nome == "" or nome.isdigit():
        print("❌ Nome inválido!")
        return

    try:
        preco = float(input("Preço: ").replace(",", "."))
    except:
        print("❌ Preço inválido!")
        return

    try:
        quantidade = int(input("Quantidade: "))
    except:
        print("❌ Quantidade inválida!")
        return

    fazenda_id = input("ID da fazenda (ou ENTER para nenhum): ").strip()

    if fazenda_id == "":
        fazenda_id = None

    cursor.execute("""
        INSERT INTO produtos (nome, preco, quantidade, fazenda_id)
        VALUES (?, ?, ?, ?)
    """, (nome, preco, quantidade, fazenda_id))

    conn.commit()
    conn.close()

    print("✅ Produto cadastrado com sucesso!")

    # ... validações ...

    lista = fazendas.listar_fazendas_simples()

    if not lista:
        print("❌ Nenhuma fazenda cadastrada.")
        input("ENTER para voltar...")
        conn.close()
        return

    for f in lista:
        print(f"{f[0]} - {f[1]}")

    while True:
        try:
            fazenda_id = int(input("Escolha o ID da fazenda (0 para cancelar): "))

            if fazenda_id == 0:
                print("❌ Cadastro cancelado.")
                conn.close()
                input("\nPressione ENTER para voltar ao menu...")
                return

            ids_validos = [f[0] for f in lista]

            if fazenda_id in ids_validos:
                break
            else:
                print("❌ ID de fazenda não existe. Tente novamente.")

        except ValueError:
            print("❌ Digite um número válido para o ID da fazenda.")

    preco = float(input("Preço: ").replace(",", "."))
    quantidade = int(input("Quantidade: "))

    cursor.execute("""
        INSERT INTO produtos (nome, preco, quantidade, fazenda_id)
        VALUES (?, ?, ?, ?)
""", (nome, preco, quantidade, fazenda_id))

    conn.commit()
    conn.close()

    print("✔ Produto cadastrado com sucesso!")
    input("Pressione ENTER para voltar ao menu...")
    return
    
    
def listar():
    conn, cursor = conectar()

    try:
        cursor.execute("""
        SELECT produtos.id, produtos.nome, produtos.preco, produtos.quantidade, fazendas.nome
        FROM produtos
        LEFT JOIN fazendas ON produtos.fazenda_id = fazendas.id
        """)

        produtos = cursor.fetchall()

        for p in produtos:
            print("\n------------------")
            print(f"ID: {p[0]}")
            print(f"Produto: {p[1]}")
            print(f"Preço: {p[2]}")
            print(f"Quantidade: {p[3]}")
            print(f"Fazenda: {p[4]}")

    finally:
        conn.close()

def sugestao_preco():
    conn, cursor = conectar()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    #print(produtos)

    if not produtos:
        print("Nenhum produto cadastrado.")
        conn.close()
        return

    print("\n=== SUGESTÃO DE PREÇOS ===")

    for p in produtos:
        
        
        nome = p[1]
        preco = p[2]
        quantidade = p[3]

       
        if quantidade <= 5:
           preco_sugerido = preco * 1.10
           motivo = "Estoque baixo"
        elif quantidade >= 20:
            preco_sugerido = preco * 0.95
            motivo = "Estoque alto"
        else:
            preco_sugerido = preco
            motivo = "Estoque normal"

        print("\n------------------")
        print(f"Produto: {nome}")
        print(f"Preço atual: R$ {preco:.2f}")
        print(f"Quantidade: {quantidade}")
        print(f"Preço sugerido: R$ {preco_sugerido:.2f}")
        print(f"Motivo: {motivo}")

    conn.close()    

def alerta_estoque_baixo():
    conn, cursor = conectar()

    cursor.execute("SELECT nome, quantidade FROM produtos WHERE quantidade <= 5")
    itens = cursor.fetchall()

    if not itens:
        print("✔ Nenhum produto com estoque baixo")
    else:
        print("\n⚠ PRODUTOS COM ESTOQUE BAIXO:")
        for i in itens:
            texto = "unidade" if i[1] == 1 else "unidades"
            print(f"- {i[0]} ({i[1]} {texto})")

    conn.close()     


def buscar():
    conn, cursor = conectar()

    nome = input("Nome do produto: ")

    cursor.execute("SELECT * FROM produtos WHERE nome LIKE ?", ('%' + nome + '%',))
    resultados = cursor.fetchall()

    if not resultados:
        print("Nenhum produto encontrado.")
    else:
        for p in resultados:
            print("\n------------------")
            print(f"ID: {p[0]}")
            print(f"Produto: {p[1]}")
            print(f"Preço: R$ {p[2]}")
            print(f"Quantidade: {p[3]}")


    conn.close()


def registrar_venda():
    conn, cursor = conectar()

    try:
        id_produto = int(input("ID do produto: "))

        cursor.execute("SELECT nome, preco, quantidade FROM produtos WHERE id = ?", (id_produto,))
        produto = cursor.fetchone()

        if not produto:
            print("❌ Produto não encontrado.")
            return

        print(f"\nProduto: {produto[0]}")
        print(f"Estoque atual: {produto[2]}")

        quantidade_vendida = int(input("Quantidade vendida: "))

        if quantidade_vendida <= 0:
            print("❌ Quantidade inválida.")
            return

        if quantidade_vendida > produto[2]:
            print("❌ Estoque insuficiente.")
            return

        preco_venda = float(input("Preço de venda unitário: ").replace(",", "."))

        novo_estoque = produto[2] - quantidade_vendida

        # Atualiza estoque
        cursor.execute("""
            UPDATE produtos
            SET quantidade = ?
            WHERE id = ?
        """, (novo_estoque, id_produto))

        # Registra venda
        from datetime import datetime
        data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO vendas (produto_id, quantidade, preco_venda, data_venda)
            VALUES (?, ?, ?, ?)
        """, (id_produto, quantidade_vendida, preco_venda, data))

        cursor.execute("SELECT * FROM vendas")
        print(cursor.fetchall())

        print("DEBUG: venda gravada")

        conn.commit()

        print("✅ Venda registrada com sucesso!")

    except ValueError:
        print("❌ Entrada inválida.")

    conn.close() 


def historico_vendas():
    conn, cursor = conectar()

    cursor.execute("""
        SELECT v.id, p.nome, v.quantidade, v.preco_venda, v.data_venda
        FROM vendas v
        JOIN produtos p ON p.id = v.produto_id
        ORDER BY v.id DESC
    """)

    vendas = cursor.fetchall()

    if not vendas:
        print("❌ Nenhuma venda registrada.")
    else:
        print("\n===== HISTÓRICO DE VENDAS =====")
        for v in vendas:
            print("\n------------------")
            print(f"ID Venda: {v[0]}")
            print(f"Produto: {v[1]}")
            print(f"Quantidade: {v[2]}")
            print(f"Preço: R$ {v[3]}")
            print(f"Data: {v[4]}")

    conn.close()

def faturamento_total():
    conn, cursor = conectar()

    cursor.execute("""
        SELECT SUM(quantidade * preco_venda)
        FROM vendas
    """)

    resultado = cursor.fetchone()[0]

    if resultado is None:
        print("❌ Nenhuma venda registrada.")
    else:
        print("\n💰 ===== FATURAMENTO TOTAL =====")
        print(f"Total vendido: R$ {resultado:.2f}")

    conn.close()    


def apagar():
    conn, cursor = conectar()

    try:
        id_prod = int(input("Digite o ID do produto que deseja apagar: "))
    except ValueError:
        print("ID inválido!")
        conn.close()
        return

    cursor.execute("SELECT * FROM produtos WHERE id = ?", (id_prod,))
    produto = cursor.fetchone()

    if not produto:
        print("Produto não encontrado!")
        conn.close()
        return

    confirmar = input(f"Tem certeza que deseja apagar '{produto[1]}'? (s/n): ")

    if confirmar.lower() == "s":
        cursor.execute("DELETE FROM produtos WHERE id = ?", (id_prod,))
        conn.commit()
        print("Produto removido com sucesso!")
    else:
        print("Ação cancelada.")
        


   
    conn.close()
    
def dashboard():
    conn, cursor = conectar()

    cursor.execute("SELECT COUNT(*) FROM produtos")
    total_produtos = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(quantidade * preco) FROM produtos")
    valor_total = cursor.fetchone()[0]
    if valor_total is None:
        valor_total = 0

    cursor.execute("SELECT SUM(quantidade) FROM produtos")
    estoque_total = cursor.fetchone()[0]
    if estoque_total is None:
       estoque_total = 0


    cursor.execute("SELECT AVG(preco) FROM produtos")
    media_preco = cursor.fetchone()[0]
    if media_preco is None:
        media_preco = 0

    cursor.execute("SELECT COUNT(*) FROM produtos WHERE quantidade <= 5")
    estoque_baixo = cursor.fetchone()[0]


    cursor.execute("SELECT nome FROM produtos ORDER BY preco DESC LIMIT 1")
    mais_caro = cursor.fetchone()

    cursor.execute("SELECT nome FROM produtos ORDER BY preco ASC LIMIT 1")
    mais_barato = cursor.fetchone()

    # 🔥 inteligência simples
    if estoque_total < 20:
        status = "⚠ ESTOQUE BAIXO"
    else:
        status = "✔ ESTOQUE OK"
 

    print("\n=== DASHBOARD AGROMARKET ===")
    print(f"Total de produtos: {total_produtos}")
    print(f"Valor total do estoque: R$ {valor_total:.2f}")
    print(f"Quantidade total: {estoque_total}")
    print(f"Média de preço: R$ {media_preco:.2f}")
    print(f"Produtos críticos: {estoque_baixo}")
    print(f"Produto mais caro: {mais_caro[0] if mais_caro else 'N/A'}")
    print(f"Produto mais barato: {mais_barato[0] if mais_barato else 'N/A'}")
    print(f"Status geral: {status}")

    
   
    conn.close()    

def dashboard_mercado():
    conn, cursor = conectar()

    # Faturamento total
    cursor.execute("""
        SELECT SUM(quantidade * preco_venda)
        FROM vendas
    """)
    faturamento = cursor.fetchone()[0] or 0

    # Total de produtos
    cursor.execute("SELECT COUNT(*) FROM produtos")
    total_produtos = cursor.fetchone()[0]

    # Total de fazendas
    cursor.execute("SELECT COUNT(*) FROM fazendas")
    total_fazendas = cursor.fetchone()[0]

    # Total de vendas
    cursor.execute("SELECT COUNT(*) FROM vendas")
    total_vendas = cursor.fetchone()[0]

    print("\n📊 ===== DASHBOARD AGROMARKET =====")
    print(f"💰 Faturamento total: R$ {faturamento:.2f}")
    print(f"📦 Total de produtos: {total_produtos}")
    print(f"🌾 Total de fazendas: {total_fazendas}")
    print(f"🧾 Total de vendas: {total_vendas}")

    conn.close()     

    