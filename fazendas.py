import fazendas
from banco import conectar
from banco import conectar


def cadastrar_fazenda():
    conn, cursor = conectar()

    nome = input("Nome da fazenda: ")
    

    if not nome:
        print("❌ Nome da fazenda não pode ficar vazio.")
        input("Pressione ENTER para continuar...")
        return

    if nome.isdigit():
        print("❌ O nome da fazenda não pode conter apenas números.")
        input("Pressione ENTER para continuar...")
        return
    
    proprietario = input("Proprietário: ")
    cidade = input("Cidade: ")
    area = float(input("Área (hectares): "))

    cursor.execute("""
    INSERT INTO fazendas (nome, proprietario, cidade, area)
    VALUES (?, ?, ?, ?)
    """, (nome, proprietario, cidade, area))

    conn.commit()
    
    print("✅ Fazenda cadastrada com sucesso!")

    conn.close()

    input("\n✔ Pressione ENTER para voltar ao menu...")

    

    
def listar_fazendas():
    conn, cursor = conectar()

    cursor.execute("SELECT id, nome FROM fazendas")
    fazendas = cursor.fetchall()

    if not fazendas:
        print("❌ Nenhuma fazenda cadastrada.")
        conn.close()
        return

    print("\n=== LISTA DE FAZENDAS ===\n")

    for id_fazenda, nome in fazendas:
        print(f"{id_fazenda} - {nome}")

    input("\n✔ Pressione ENTER para voltar ao menu...")

    conn.close()


def listar_fazendas_simples():
    conn, cursor = conectar()

    cursor.execute("SELECT id, nome FROM fazendas")
    fazendas = cursor.fetchall()

    input("\n✔ Pressione ENTER para voltar ao menu...")

    conn.close()
    return fazendas


def editar_fazenda():
    conn, cursor = conectar()

    id_fazenda = input("ID da fazenda: ")

    novo_nome = input("Novo nome da fazenda: ")

    if not novo_nome:
        print("❌ O nome da fazenda não pode ficar vazio.")
        input("Pressione ENTER para continuar...")
        return

    if novo_nome.isdigit():
        print("❌ O nome da fazenda não pode conter apenas números.")
        input("Pressione ENTER para continuar...")
        return

    novo_proprietario = input("Novo proprietário: ")

    while True:
        nova_cidade = input("Nova cidade: ")

        if all(part.isalpha() for part in nova_cidade.split()):
            break
        else:
             print("❌ Cidade inválida. Use apenas letras.")
    nova_area = float(input("Nova área (hectares): "))

    cursor.execute("""
    UPDATE fazendas
    SET nome = ?, proprietario = ?, cidade = ?, area = ?
    WHERE id = ?
    """, (novo_nome, novo_proprietario, nova_cidade, nova_area, id_fazenda))

    conn.commit()

    if cursor.rowcount > 0:
        print("✅ Fazenda atualizada com sucesso!")
    else:
        print("❌ Fazenda não encontrada.")

        input("\n✔ Pressione ENTER para voltar ao menu...")

    conn.close()

def excluir_fazenda():
    conn, cursor = conectar()

    try:
        id_fazenda = int(input("Digite o ID da fazenda para excluir: "))
    except ValueError:
        print("❌ ID inválido!")

        input("\n✔ Pressione ENTER para voltar ao menu...")
        
        conn.close()
        return

    # 🔥 VERIFICAR SE TEM PRODUTOS
    cursor.execute("""
       SELECT id, nome, quantidade
       FROM produtos
       WHERE fazenda_id = ?
 """,  (id_fazenda,))
    

    produtos = cursor.fetchall()

    if produtos:
       print("\n❌ Não é possível excluir esta fazenda.")
       print("\nProdutos vinculados:")

       for id_produto, nome, quantidade in produtos:
           print(f"- ID {id_produto} | {nome} ({quantidade} unidades)")

       input("\n✔ Pressione ENTER para voltar ao menu...")
       conn.close()
       return

 

    # 🔥 VERIFICAR SE FAZENDA EXISTE
    cursor.execute("SELECT * FROM fazendas WHERE id = ?", (id_fazenda,))
    fazenda = cursor.fetchone()

    if not fazenda:
        print("❌ Fazenda não encontrada!")
        conn.close()
        return

    confirmar = input(f"Tem certeza que deseja excluir a fazenda '{fazenda[1]}'? (s/n): ")

    if confirmar.lower() == "s":
        cursor.execute("DELETE FROM fazendas WHERE id = ?", (id_fazenda,))
        conn.commit()
        print("✅ Fazenda excluída com sucesso!")
    else:
        print("Ação cancelada.")

    conn.close()

def relatorio_fazendas():
    conn, cursor = conectar()

    cursor.execute("SELECT COUNT(*) FROM fazendas")
    total_fazendas = cursor.fetchone()[0]

    cursor.execute("SELECT SUM(area) FROM fazendas")
    area_total = cursor.fetchone()[0]

    if area_total is None:
        area_total = 0

    print("\n===== RELATÓRIO DE FAZENDAS =====")
    print(f"Total de fazendas cadastradas: {total_fazendas}")
    print(f"Área total cadastrada: {area_total} hectares")

    conn.close()   

def relatorio_fazendas():
    conn, cursor = conectar()

    cursor.execute("SELECT * FROM fazendas")
    fazendas = cursor.fetchall()

    if not fazendas:
        print("❌ Nenhuma fazenda cadastrada.")
        conn.close()
        return

    print("\n=== RELATÓRIO DE FAZENDAS ===")

    area_total = 0

    for f in fazendas:
        print("\n------------------")
        print(f"ID: {f[0]}")
        print(f"Nome: {f[1]}")
        print(f"Proprietário: {f[2]}")
        print(f"Cidade: {f[3]}")
        print(f"Área: {f[4]} hectares")

        area_total += f[4]

    print("\n========================")
    print(f"Total de fazendas: {len(fazendas)}")
    print(f"Área total: {area_total} hectares")

    input("\n✔ Pressione ENTER para voltar ao menu...")

    conn.close()                  