import json

# Lista os objetos por tipo
def listar_objetos(tipo=None):
    
    # Carrega os objetos cadastrados
    with open("banco_dados.json", "r", encoding="utf-8") as arquivo:
        objetos = json.load(arquivo)

    if tipo == "perdido":
        titulo = "OBJETOS PERDIDOS"
    elif tipo == "encontrado":
        titulo = "OBJETOS ENCONTRADOS"
    else:
        titulo = "TODOS OS OBJETOS"

    print(f"\n=== {titulo} ===")

    # Filtra os objetos pelo tipo
    if tipo is not None:
        objetos = [
            objeto for objeto in objetos
            if objeto["tipo"].lower() == tipo
        ]

    if len(objetos) == 0:
        print("Nenhum objeto encontrado.")
        return

    print("-" * 75)
    print(f"{'NOME':<20} {'CATEGORIA':<20} {'LOCAL':<20} {'DATA':<15}")
    print("-" * 75)

    # Exibe os objetos encontrados
    for objeto in objetos:
        print(
            f"{objeto['nome'][:19]:<20} "
            f"{objeto['categoria'][:19]:<20} "
            f"{objeto['local'][:19]:<20} "
            f"{objeto['data'][:14]:<15}"
        )

    print("-" * 80)

# Lista os objetos perdidos
def listar_perdidos():
    listar_objetos("perdido")

# Lista os objetos encontrados
def listar_encontrados():
    listar_objetos("encontrado")

# Consulta um objeto pelo nome
def consultar_objeto():
    with open("banco_dados.json", "r", encoding="utf-8") as arquivo:
        objetos = json.load(arquivo)

    print("\n=== CONSULTAR OBJETO ===")

    if len(objetos) == 0:
        print("Nenhum objeto cadastrado.")
        return

    nome_busca = input("Digite o nome do objeto que deseja consultar: ").strip()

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
        print(f"Opção: {i}")
        print("Nome:", objeto["nome"])
        print("Local:", objeto["local"])
        print("Tipo:", objeto["tipo"])

    # Permite selecionar um dos objetos
    while True:
        try:
            escolha = int(input("\nDigite o número do objeto que deseja consultar: "))

            if 1 <= escolha <= len(encontrados):
                break

            print("Opção inválida! Escolha um número da lista.")

        except ValueError:
            print("Digite apenas números!")

    objeto = encontrados[escolha - 1]

    print("\n=== DETALHES DO OBJETO ===")
    print("Nome:", objeto["nome"])
    print("Categoria:", objeto["categoria"])
    print("Descrição:", objeto["descricao"])
    print("Local:", objeto["local"])
    print("Data:", objeto["data"])
    print("Tipo:", objeto["tipo"])