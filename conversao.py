# 1. Função para converter Celsius em Fahrenheit
def celsius_para_fahrenheit(c):
    # Aplica a fórmula de conversão de temperatura
    fahrenheit = (c * 9/5) + 32
    return fahrenheit




# 2. Função para converter quilômetros em milhas
def km_para_milhas(km):
    # Multiplica os quilômetros pelo fator de conversão
    milhas = km * 0.621371
    return milhas




# 3. Função para converter quilogramas em libras
def kg_para_libras(kg):
    # Multiplica os quilogramas pelo fator de conversão
    libras = kg * 2.20462
    return libras




# 4. Menu principal do programa
while True:


    print("\n===== CONVERSOR DE UNIDADES =====")
    print("1 - Celsius para Fahrenheit")
    print("2 - Quilômetros para Milhas")
    print("3 - Quilogramas para Libras")
    print("0 - Sair")


    opcao = input("Escolha uma opção: ")


    if opcao == "1":
        c = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(c)
        print(f"Temperatura em Fahrenheit: {resultado:.2f} °F")


    elif opcao == "2":
        km = float(input("Digite a distância em quilômetros: "))
        resultado = km_para_milhas(km)
        print(f"Distância em milhas: {resultado:.2f}")


    elif opcao == "3":
        kg = float(input("Digite o peso em quilogramas: "))
        resultado = kg_para_libras(kg)
        print(f"Peso em libras: {resultado:.2f}")


    elif opcao == "0":
        print("Programa encerrado. Obrigado!")
        break


    else:
        print("Opção inválida! Tente novamente.")