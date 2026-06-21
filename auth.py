from banco import conectar

def login():
    conn, cursor = conectar()

    print("\n=== LOGIN ===")
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    cursor.execute("""
    SELECT * FROM usuarios
    WHERE usuario=? AND senha=?
    """, (usuario, senha))

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        print("Acesso permitido!")
        return True
    else:
        print("Acesso negado!")
        return False
    