import json

# Verifica se o campo foi preenchido
def obter_texto_obrigatorio(mensagem):
    while True:
        valor = input(mensagem).strip()

        if valor != "":
            return valor

        print("Este campo não pode ficar vazio!")

# Verifica o tipo do objeto
def obter_tipo_objeto():
    while True:
        tipo = input("O objeto foi perdido ou encontrado? ").strip().lower()

        if tipo == "perdido" or tipo == "encontrado":
            return tipo

        print("Opção inválida! Digite perdido ou encontrado.")

# Cadastra um novo objeto
def cadastrar_objeto():
    print("\n=== CADASTRO DE OBJETO ===")

    nome = obter_texto_obrigatorio("Nome do objeto: ")
    categoria = obter_texto_obrigatorio("Categoria: ")
    descricao = obter_texto_obrigatorio("Descrição: ")
    local = obter_texto_obrigatorio("Local onde foi perdido/encontrado: ")
    data = obter_texto_obrigatorio("Data: ")
    tipo = obter_tipo_objeto()

    # Carrega os objetos cadastrados
    with open("banco_dados.json", "r", encoding="utf-8") as arquivo:
        objetos = json.load(arquivo)

    objeto = {
        "nome": nome,
        "categoria": categoria,
        "descricao": descricao,
        "local": local,
        "data": data,
        "tipo": tipo
    }

    objetos.append(objeto)

    # Salva os dados no arquivo JSON
    with open("banco_dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(objetos, arquivo, indent=4, ensure_ascii=False)

    print("\nObjeto cadastrado e salvo com sucesso!")