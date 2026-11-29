import json

# Exclui um objeto cadastrado
def excluir_objeto():
    # Carrega os objetos cadastrados
    with open("banco_dados.json", "r", encoding="utf-8") as arquivo:
        objetos = json.load(arquivo)

    print("\n=== EXCLUIR OBJETO ===")

    if len(objetos) == 0:
        print("Nenhum objeto cadastrado.")
        return

    nome_busca = input("Digite o nome do objeto que deseja excluir: ").strip()

    if nome_busca == "":
        print("O nome não pode ficar vazio!")
        return

    encontrados = []

    # Procura objetos com o nome informado
    for objeto in objetos:
        if objeto["nome"].lower() == nome_busca.lower():
            encontrados.append(objeto)

    if len(encontrados) == 0:
        print("\nObjeto não encontrado.")
        return

    print(f"\n{len(encontrados)} objeto(s) encontrado(s)!")

    # Mostra as opções encontradas
    for i, objeto in enumerate(encontrados, start=1):
        print("\n--------------------------")
        print("Opção:", i)
        print("Nome:", objeto["nome"])
        print("Local:", objeto["local"])
        print("Tipo:", objeto["tipo"])

    # Permite selecionar o objeto
    while True:
        try:
            escolha = int(input("\nDigite o número do objeto que deseja excluir: "))

            if 1 <= escolha <= len(encontrados):
                break

            print("Opção inválida! Escolha um número da lista.")

        except ValueError:
            print("Digite apenas números!")

    objeto = encontrados[escolha - 1]

    print("\n=== OBJETO SELECIONADO ===")
    print("Nome:", objeto["nome"])
    print("Categoria:", objeto["categoria"])
    print("Descrição:", objeto["descricao"])
    print("Local:", objeto["local"])
    print("Data:", objeto["data"])
    print("Tipo:", objeto["tipo"])

    # Confirma a exclusão
    confirmar = input("\nDeseja realmente excluir? (s/n): ").strip().lower()

    if confirmar == "s":
        objetos.remove(objeto)

        # Salva a lista atualizada
        with open("banco_dados.json", "w", encoding="utf-8") as arquivo:
            json.dump(objetos, arquivo, indent=4, ensure_ascii=False)

        print("\nObjeto excluído com sucesso!")

    else:
        print("\nExclusão cancelada!")