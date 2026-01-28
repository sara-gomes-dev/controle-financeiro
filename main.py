from sistema.arquivos import carregar_dados
from sistema.menu import mostrar_menu
from sistema.financeiro import (
    adicionar_receita,
    adicionar_despesa,
    ver_saldo,
    listar_movimentacoes
)

dados = carregar_dados()

while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        adicionar_receita(dados)
    elif opcao == "2":
        adicionar_despesa(dados)
    elif opcao == "3":
        ver_saldo(dados)
    elif opcao == "4":
        listar_movimentacoes(dados)
    elif opcao == "0":
        print("👋 Saindo do sistema...")
        break
    else:
        print("❗ Opção inválida. Escolha entre 0 e 4.")
