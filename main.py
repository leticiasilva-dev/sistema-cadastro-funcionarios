import json

def salvar_funcionarios():
    with open("funcionarios.json", "w", encoding="utf-8") as arquivo:
        json.dump(funcionarios, arquivo, ensure_ascii=False, indent=4)

def carregar_funcionarios():
    try:
        with open("funcionarios.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except FileNotFoundError:
        return []

funcionarios = carregar_funcionarios()

def gerar_id():
    if len(funcionarios) == 0:
        return 1

    return max(funcionario["id"] for funcionario in funcionarios) + 1

while True:
    print("\n=== SISTEMA DE CADASTRO DE FUNCIONÁRIOS ===")
    print("1 - Cadastrar funcionário")
    print("2 - Listar funcionários")
    print("3 - Buscar funcionário")
    print("4 - Excluir funcionário")
    print("5 - Sair")

    opcao = input("\nEscolha uma opção: ")
    print(f"Você digitou: [{opcao}]")
 
    if opcao == "1":
        nome = input("Nome: ")
        cargo = input("Cargo: ")
        salario = float(input("Salário: "))
        
        funcionario = {
            "id": gerar_id(),
            "nome": nome,
            "cargo": cargo,
            "salario": salario
        }
        
        funcionarios.append(funcionario)
        salvar_funcionarios()
        
        print("Funcionário cadastrado com sucesso!")

    elif opcao == "2":
        
        if len(funcionarios) == 0:
            print("Nenhum funcionário cadastrado.")
            
        else:
            print("\n=== FUNCIONÁRIOS CADASTRADOS ===")
            
            for funcionario in funcionarios:
                
                print(f"""
    ID: {funcionario['id']}
    Nome: {funcionario['nome']}
    Cargo: {funcionario['cargo']}
    Salário: R$ {funcionario['salario']:.2f}
    ----------------------------
    """)

    elif opcao == "3":

     nome_busca = input("Digite o nome do funcionário: ")

     encontrado = False

     for funcionario in funcionarios:

        if funcionario["nome"].lower() == nome_busca.lower():

            print(f"""
ID: {funcionario['id']}
Nome: {funcionario['nome']}
Cargo: {funcionario['cargo']}
Salário: R$ {funcionario['salario']:.2f}
""")

            encontrado = True
            break

    if not encontrado:
        print("Funcionário não encontrado.")

    elif opcao == "4":

     id_excluir = int(input("Digite o ID do funcionário que deseja excluir: "))

     encontrado = False

     for funcionario in funcionarios:

        if funcionario["id"] == id_excluir:

            funcionarios.remove(funcionario)
            salvar_funcionarios()

            print("Funcionário excluído com sucesso!")

            encontrado = True
            break

    if not encontrado:
        print("Funcionário não encontrado.")

    elif opcao == "5":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")
