import json
from cadastro import obter_texto_obrigatorio, obter_tipo_objeto

# Atualiza um objeto cadastrado
def atualizar_objeto():
    # Carrega os objetos cadastrados
    with open("banco_dados.json", "r", encoding="utf-8") as arquivo:
        objetos = json.load(arquivo)

    print("\n=== ATUALIZAR OBJETO ===")

    if len(objetos) == 0:
        print("Nenhum objeto cadastrado.")
        return

    nome_busca = obter_texto_obrigatorio(
        "Digite o nome do objeto que deseja atualizar: "
    )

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
            escolha = int(input("\nDigite o número do objeto que deseja atualizar: "))

            if 1 <= escolha <= len(encontrados):
                break

            print("Opção inválida! Escolha um número da lista.")

        except ValueError:
            print("Digite apenas números!")

    objeto = encontrados[escolha - 1]

    print("\nObjeto selecionado!")

    # Solicita os novos dados
    objeto["nome"] = obter_texto_obrigatorio("Novo nome: ")
    objeto["categoria"] = obter_texto_obrigatorio("Nova categoria: ")
    objeto["descricao"] = obter_texto_obrigatorio("Nova descrição: ")
    objeto["local"] = obter_texto_obrigatorio("Novo local: ")
    objeto["data"] = obter_texto_obrigatorio("Nova data: ")
    objeto["tipo"] = obter_tipo_objeto()

    # Salva as alterações no arquivo JSON
    with open("banco_dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(objetos, arquivo, indent=4, ensure_ascii=False)

    print("\nObjeto atualizado com sucesso!")