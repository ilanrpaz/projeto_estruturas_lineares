fila = []

while True:
    print("\n1 - Adicionar aluno")
    print("2 - Atender aluno")
    print("3 - Ver fila")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome do aluno: ")
        fila.append(nome)

    elif opcao == "2":
        if len(fila) > 0:
            atendido = fila.pop(0)
            print("Atendido:", atendido)
        else:
            print("Fila vazia!")

    elif opcao == "3":
        print("Fila:", fila)

    elif opcao == "4":
        break

    else:
        print("Opção inválida!")