# Verificando se o número é par ou ímpar


print("=== Verificador de Número Par ou Ímpar ===")
numero = int(input("Digite um número inteiro: "))
if numero % 2 == 0:
    print(f"O número {numero} é PAR!")

else:
    print(f"O número {numero} é ÍMPAR!")





# Múltiplos de 3

print("=== Múltiplos de 3 entre 1 e 50 ===")

for numero in range(1, 51):

    if numero % 3 == 0:
        print(numero)
        
        
        # Calculando a média de 4 notas


print("=== Sistema de Notas do Aluno ===")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4) / 4
if media >= 7:
    print("Aluno aprovado!")

elif media >= 5:
    print("Aluno em recuperação!")

else:
    print("Aluno reprovado!")