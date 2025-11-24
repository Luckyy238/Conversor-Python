from conversor import celsius_para_fahrenheit, fahrenheit_para_celsius

def menu():
    print("\n==== Conversor de Temperatura ====")
    print("1 - Converter Celsius para Fahrenheit")
    print("2 - Converter Fahrenheit para Celsius")
    print("3 - Sair")

    return input("Escolha uma opção: ")

while True:
    opcao = menu()

    if opcao == "1":
        c = float(input("Digite a temperatura em °C: "))
        print("Resultado:", celsius_para_fahrenheit(c), "°F")

    elif opcao == "2":
        f = float(input("Digite a temperatura em °F: "))
        print("Resultado:", fahrenheit_para_celsius(f), "°C")

    elif opcao == "3":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
