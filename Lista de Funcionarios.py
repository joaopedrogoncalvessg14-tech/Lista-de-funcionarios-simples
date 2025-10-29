funcionarios = []
salarios = []

while True:
    print("\n=== Sistema de Funcionários ===")
    print("1. Adicionar funcionário")
    print("2. Listar funcionários")
    print("3. Buscar funcionário por nome")
    print("4. Calcular média salarial")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do funcionário: ")
        salario = float(input("Salário: "))
        funcionarios.append(nome)
        salarios.append(salario)
        print("Funcionário adicionado!")

    elif opcao == "2":
        if len(funcionarios) == 0:
            print(" Nenhum funcionário cadastrado.")
        else:
            print("\n Lista de Funcionários:")
            i = 0
            while i < len(funcionarios):
                print(f"{funcionarios[i]} - R${salarios[i]:.2f}")
                i += 1

    elif opcao == "3":
        nome_busca = input("Digite o nome para buscar: ")
        if nome_busca in funcionarios:
            pos = funcionarios.index(nome_busca)
            print(f" Encontrado: {funcionarios[pos]} - R${salarios[pos]:.2f}")
        else:
            print(" Funcionário não encontrado.")

    elif opcao == "4":
        if len(salarios) == 0:
            print(" Nenhum funcionário cadastrado.")
        else:
            media = sum(salarios) / len(salarios)
            print(f" Média salarial: R${media:.2f}")

    elif opcao == "5":
        print(" Saindo...")
        break

    else:
        print(" Opção inválida!")
