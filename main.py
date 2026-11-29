# Importa as funções do sistema
from cadastro import cadastrar_objeto
from consultas import (
    listar_perdidos,
    listar_encontrados,
    consultar_objeto
)
from atualizacoes import atualizar_objeto
from exclusoes import excluir_objeto

# Mostra o menu principal
def mostrar_menu():

    # Mantém o menu em execução
    while True:
        print("\n==============================")
        print("SISTEMA DE ACHADOS E PERDIDOS")
        print("==============================")
        print("1 - Cadastrar objeto")
        print("2 - Consultar objetos")
        print("3 - Atualizar objeto")
        print("4 - Excluir objeto")
        print("5 - Sair")

        # Recebe a opção escolhida
        opcao = input("Escolha uma opção: ").strip()

        # Cadastra um objeto
        if opcao == "1":
            cadastrar_objeto()
            input("\nPressione Enter para voltar ao menu...")

        # Acessa as consultas
        elif opcao == "2":
            print("\n=== CONSULTA DE OBJETOS ===")
            print("1 - Listar objetos perdidos")
            print("2 - Listar objetos encontrados")
            print("3 - Consultar um objeto pelo nome")

            escolha = input("Escolha uma opção: ").strip()

            # Lista os objetos perdidos
            if escolha == "1":
                listar_perdidos()

            # Lista os objetos encontrados
            elif escolha == "2":
                listar_encontrados()

            # Pesquisa pelo nome
            elif escolha == "3":
                consultar_objeto()

            else:
                print("Opção inválida!")

            input("\nPressione Enter para voltar ao menu...")

        # Atualiza um objeto
        elif opcao == "3":
            atualizar_objeto()
            input("\nPressione Enter para voltar ao menu...")

        # Exclui um objeto
        elif opcao == "4":
            excluir_objeto()
            input("\nPressione Enter para voltar ao menu...")

        # Encerra o sistema
        elif opcao == "5":
            print("\nEncerrando o sistema...")
            break

        # Trata opções inválidas
        else:
            print("\nOpção inválida! Tente novamente.")
            input("\nPressione Enter para voltar ao menu...")

# Inicia o sistema
mostrar_menu()