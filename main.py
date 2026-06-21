from banco import conectar
from mercado import criar_tabelas
from auth import login
import fazendas
from IA_AgroMarket import ia_agromarket
import produtos
import fazendas
from mercado import registrar_venda
from produtos import historico_vendas
from produtos import faturamento_total
from mercado import alertar_estoque_baixo
from mercado import produto_mais_vendido
from mercado import painel_geral
from mercado import ver_auditoria
from mercado import registrar_logs



def login():
    conn, cursor = conectar()

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    cursor.execute("""
        SELECT perfil
        FROM usuarios
        WHERE usuario = ? AND senha = ?
    """, (usuario, senha))

    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        print(f"\n✅ Login realizado! Perfil: {resultado[0]}")
        return resultado[0]
    else:
        print("❌ Usuário ou senha inválidos.")
        return None


criar_tabelas()

perfil = None

while perfil is None:
    perfil = login()

print("🤖 Sistema de IA inicializado com sucesso")

while True:
    
    print("\n=== AGROMARKET AI ===")
    print("1 - Cadastrar produstos")
    print("2 - Listar produtos")
    print("3 - Buscar produtos")
    print("4 - Ecluir produtos")
    print("5 - Alertar estoque baixo")
    print("6 - Sugestão de preço")
    print("7 - Relatório IA")
    print("8 - Dashboard")
    print("9 - Sair")
    print("10 - Cadastrar Fazenda")
    print("11 - Listar Fazendas")
    print("12 - Editar Fazenda")
    print("13 - Excluir Fazenda")
    print("14 - Relatório de Fazendas")
    print("15 - Registrar Venda")
    print("16 - Histórico_Vendas")
    print("17 - Faturamento_Total")
    print("18 - Alertar_estoque_baixo")
    print("19 - Produto_mais_vendido")
    print("20 - Painel_geral")
    print("21 - Auditoria")
    

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        produtos.cadastrar()

    elif opcao == "2":
        produtos.listar()

    elif opcao == "3":
        produtos.buscar()

    elif opcao == "4":
        produtos.apagar()

    elif opcao == "5":
        produtos.alerta_estoque_baixo()

    elif opcao == "6":
        produtos.sugestao_preco()
        

    elif opcao == "7":
        ia_agromarket()

    elif opcao == "8":
        produtos.dashboard()

    elif opcao == "9":
        print("Saindo do sistema...")
        break

    elif opcao == "10":
        fazendas.cadastrar_fazenda() 
           

    elif opcao == "11":
        fazendas.listar_fazendas()

    elif opcao == "12":
        fazendas.editar_fazenda() 

    elif opcao == "13":
        fazendas.excluir_fazenda() 

    elif opcao == "14":
        fazendas.relatorio_fazendas() 

    elif opcao == "15":
        registrar_venda()    

    elif opcao == "16":   
        historico_vendas()

    elif opcao == "17":
        faturamento_total()  

    elif opcao == "18":
        alertar_estoque_baixo() 

    elif opcao == "19":
        produto_mais_vendido()

    elif opcao == "20":
        painel_geral()

    elif opcao == "21":
        ver_auditoria()    

    else:
        print("❌ Opção inválida")