# Sistema de Achados e Perdidos

Sistema CRUD desenvolvido em Python para o gerenciamento de objetos perdidos e encontrados.

O projeto tem como objetivo facilitar o registro, a consulta, a atualização e a exclusão de informações sobre objetos perdidos ou encontrados, ajudando na organização e na localização desses itens.

## Objetivo do Projeto

O objetivo deste projeto é desenvolver um sistema simples que facilite o gerenciamento de objetos perdidos e encontrados.

A proposta é permitir que os usuários registrem informações sobre objetos, consultem os itens cadastrados, atualizem informações quando necessário e excluam registros que não sejam mais necessários.

Dessa forma, o sistema busca tornar a organização desses registros mais prática e facilitar a identificação de objetos perdidos ou encontrados.

## Problema que o Projeto Busca Resolver

A perda de objetos em ambientes como instituições de ensino pode dificultar a localização dos itens e a identificação de seus proprietários.

Muitas vezes, as informações sobre objetos perdidos ou encontrados ficam desorganizadas, tornando a busca mais complicada.

Pensando nisso, o sistema foi desenvolvido para centralizar essas informações, permitindo registrar, consultar, atualizar e excluir os dados dos objetos de maneira simples e organizada.

## Tecnologias Utilizadas

- **Python:** linguagem de programação utilizada no desenvolvimento do sistema.
- **JSON:** formato utilizado para armazenar os dados dos objetos cadastrados.
- **Visual Studio Code:** editor de código utilizado durante o desenvolvimento.
- **Git:** ferramenta utilizada para controlar as versões do projeto.
- **GitHub:** plataforma utilizada para armazenar o código-fonte e acompanhar o desenvolvimento.

## Funcionalidades

O sistema possui as seguintes funcionalidades:

- **Cadastrar objetos:** permite registrar objetos perdidos ou encontrados, informando nome, categoria, descrição, local, data e tipo.
- **Listar objetos perdidos:** permite visualizar os objetos cadastrados com o tipo "perdido".
- **Listar objetos encontrados:** permite visualizar os objetos cadastrados com o tipo "encontrado".
- **Consultar objetos pelo nome:** permite pesquisar um objeto pelo nome. Caso existam vários objetos com o mesmo nome, o sistema apresenta as opções para que o usuário escolha o registro desejado.
- **Atualizar objetos:** permite modificar as informações de um objeto já cadastrado.
- **Excluir objetos:** permite remover um objeto do sistema, solicitando confirmação antes da exclusão.
- **Validação de dados:** impede o preenchimento de campos obrigatórios com valores vazios e verifica se o tipo informado é válido.
- **Armazenamento de dados:** mantém os registros salvos em um arquivo JSON, mesmo após o encerramento do programa.

## Estrutura do Projeto

O projeto está organizado nos seguintes arquivos e pastas:

```text
Sistema-Achados-Perdidos/
│
├── main.py
├── cadastro.py
├── consultas.py
├── atualizacoes.py
├── exclusoes.py
├── banco_dados.json
├── README.md
│
└── imagens/
    ├── menu-principal.png
    ├── cadastro.png
    ├── consulta.png
    ├── objetos-perdidos.png
    ├── objetos-encontrados.png
    ├── consulta-nome.png
    ├── atualizacao.png
    └── exclusao.png
```

## Descrição dos Arquivos

- **main.py:** arquivo principal, responsável por apresentar o menu e chamar as funcionalidades do sistema.
- **cadastro.py:** responsável pelo cadastro de novos objetos e pela validação de algumas informações.
- **consultas.py:** contém as funções para listar objetos perdidos, listar objetos encontrados e consultar objetos pelo nome.
- **atualizacoes.py:** responsável por atualizar as informações dos objetos cadastrados.
- **exclusoes.py:** contém a função responsável pela exclusão de objetos.
- **banco_dados.json:** arquivo utilizado para armazenar os registros dos objetos.
- **README.md:** documento com informações sobre o projeto e instruções de utilização.
- **imagens/:** pasta que contém as capturas de tela das funcionalidades do sistema.

## Como Executar o Projeto

### Pré-requisitos

Antes de executar o sistema, é necessário ter instalado:

- Python 3.
- Visual Studio Code (opcional, recomendado para editar o código).

### Passos para execução

1. Baixe ou clone o repositório do projeto.
2. Abra a pasta `Sistema-Achados-Perdidos` no Visual Studio Code.
3. Abra o terminal integrado do VS Code.
4. Execute o seguinte comando:

```bash
python main.py
```

5. Após a execução, o menu principal será exibido no terminal.

## Exemplos de Utilização

### 1. Cadastro de objeto

Ao escolher a opção de cadastro no menu principal, o usuário deverá informar:

- Nome do objeto;
- Categoria;
- Descrição;
- Local onde foi perdido ou encontrado;
- Data;
- Tipo (perdido ou encontrado).

Após preencher as informações, o sistema realiza o cadastro e informa que o objeto foi salvo com sucesso.

### 2. Consulta de objetos

Na opção de consulta, o usuário pode escolher entre listar os objetos perdidos, listar os objetos encontrados ou consultar um objeto pelo nome.

Caso existam vários objetos com o mesmo nome, o sistema apresenta as opções encontradas para que o usuário selecione o registro desejado.

### 3. Atualização e exclusão

O usuário pode selecionar um objeto pelo nome e atualizar suas informações.

Também é possível excluir um objeto cadastrado. Antes da exclusão, o sistema solicita uma confirmação para evitar remoções acidentais.

## Integrante

- Josiana Sandy da Silva

## Armazenamento de Dados

O sistema utiliza um arquivo JSON (`banco_dados.json`) para armazenar as informações dos objetos cadastrados.

Os dados são salvos nesse arquivo e recuperados sempre que o programa é executado, permitindo que os registros permaneçam disponíveis mesmo após o encerramento do sistema.

## Capturas de Tela

### Menu Principal

![Menu principal](imagens/menu-principal.png)

### Cadastro de Objeto

![Cadastro de objeto](imagens/cadastro.png)

### Menu de Consultas

![Menu de consultas](imagens/consulta.png)

### Listagem de Objetos Perdidos

![Objetos perdidos](imagens/objetos-perdidos.png)

### Listagem de Objetos Encontrados

![Objetos encontrados](imagens/objetos-encontrados.png)

### Consulta de Objeto pelo Nome

![Consulta pelo nome](imagens/consulta-nome.png)

### Atualização de Objeto

![Atualização de objeto](imagens/atualizacao.png)

### Exclusão de Objeto

![Exclusão de objeto](imagens/exclusao.png)