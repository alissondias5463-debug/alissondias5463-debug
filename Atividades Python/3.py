
opcao = -1

while opcao != 0:
    print(" MENU ")
    print("1 - Baião de dois")
    print("2 - Carne do sol")
    print("0 - Sair")

    opcao = int(input("Digite uma opção: "))

    if opcao == 1:
        print("Você escolheu Baião de dois!")

    elif opcao == 2:
        print("Você escolheu Carne do sol!")

    elif opcao == 0:
        print("Saindo do programa...")

    else:
        print("Opção inválida!")

print("Programa encerrado!")

