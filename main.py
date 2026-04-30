import math
import sys

# ========== EXERCÍCIO 01 ==========
def celsius_para_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def exercicio_01():
    print("\n--- Exercício 01: Conversão de Temperatura ---")
    while True:
        print("\nEscolha a conversão:")
        print("1 - Celsius para Fahrenheit")
        print("2 - Fahrenheit para Celsius")
        print("3 - Voltar ao menu principal")
        opcao = input("Digite 1, 2 ou 3: ")

        if opcao == '1':
            try:
                celsius = float(input("Digite a temperatura em Celsius: "))
                print(f"{celsius}°C = {celsius_para_fahrenheit(celsius):.2f}°F")
            except ValueError:
                print("Erro: Digite um número válido!")
        elif opcao == '2':
            try:
                fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
                print(f"{fahrenheit}°F = {fahrenheit_para_celsius(fahrenheit):.2f}°C")
            except ValueError:
                print("Erro: Digite um número válido!")
        elif opcao == '3':
            break
        else:
            print("Opção inválida! Tente novamente.")

# ========== EXERCÍCIO 02 ==========
def soma_tres(a, b, c):
    return a + b + c

def media_tres(a, b, c):
    return soma_tres(a, b, c) / 3

def exercicio_02():
    print("\n--- Exercício 02: Soma e Média de Três Números ---")
    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        n3 = float(input("Digite o terceiro número: "))
        print(f"Soma: {soma_tres(n1, n2, n3)}")
        print(f"Média: {media_tres(n1, n2, n3):.2f}")
    except ValueError:
        print("Erro: Digite números válidos!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 03 ==========
def maior_numero(a, b, c):
    return max(a, b, c)

def menor_numero(a, b, c):
    return min(a, b, c)

def exercicio_03():
    print("\n--- Exercício 03: Maior e Menor Número ---")
    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        n3 = float(input("Digite o terceiro número: "))
        print(f"Maior número: {maior_numero(n1, n2, n3)}")
        print(f"Menor número: {menor_numero(n1, n2, n3)}")
    except ValueError:
        print("Erro: Digite números válidos!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 04 ==========
def positivo_negativo(valor):
    return 'P' if valor > 0 else 'N'

def exercicio_04():
    print("\n--- Exercício 04: Verificar Positivo ou Negativo/Zero ---")
    try:
        num = float(input("Digite um número: "))
        resultado = positivo_negativo(num)
        if resultado == 'P':
            print(f"O número {num} é POSITIVO (P)")
        else:
            print(f"O número {num} é ZERO ou NEGATIVO (N)")
    except ValueError:
        print("Erro: Digite um número válido!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 05 ==========
def somaImposto(taxaImposto, custo):
    return custo * (1 + taxaImposto / 100)

def exercicio_05():
    print("\n--- Exercício 05: Cálculo de Imposto ---")
    try:
        taxa = float(input("Digite a taxa de imposto (%): "))
        custo_item = float(input("Digite o custo do item: R$ "))
        custo_com_imposto = somaImposto(taxa, custo_item)
        print(f"Custo original: R$ {custo_item:.2f}")
        print(f"Imposto aplicado: {taxa}%")
        print(f"Custo com imposto: R$ {custo_com_imposto:.2f}")
    except ValueError:
        print("Erro: Digite valores numéricos válidos!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 06 ==========
def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return None

def exercicio_06():
    print("\n--- Exercício 06: Calculadora ---")
    while True:
        print("\n--- Calculadora ---")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("5 - Voltar ao menu principal")
        opcao = input("Escolha uma opção: ")

        if opcao == '5':
            break

        if opcao in ['1', '2', '3', '4']:
            try:
                n1 = float(input("Primeiro número: "))
                n2 = float(input("Segundo número: "))

                if opcao == '1':
                    print(f"Resultado: {somar(n1, n2)}")
                elif opcao == '2':
                    print(f"Resultado: {subtrair(n1, n2)}")
                elif opcao == '3':
                    print(f"Resultado: {multiplicar(n1, n2)}")
                elif opcao == '4':
                    resultado = dividir(n1, n2)
                    if resultado is None:
                        print("Erro: Divisão por zero!")
                    else:
                        print(f"Resultado: {resultado}")
            except ValueError:
                print("Erro: Digite números válidos!")
        else:
            print("Opção inválida! Tente novamente.")

# ========== EXERCÍCIO 07 ==========
def tabuada_recursiva(numero, multiplicador=1):
    if multiplicador > 10:
        return
    print(f"{numero} x {multiplicador} = {numero * multiplicador}")
    tabuada_recursiva(numero, multiplicador + 1)

def exercicio_07():
    print("\n--- Exercício 07: Tabuada com Recursividade ---")
    try:
        n = int(input("Digite um número para ver sua tabuada: "))
        print(f"\n--- Tabuada do {n} ---")
        tabuada_recursiva(n)
    except ValueError:
        print("Erro: Digite um número inteiro válido!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 08 ==========
def area_circulo(raio):
    return math.pi * raio ** 2

def exercicio_08():
    print("\n--- Exercício 08: Área do Círculo ---")
    try:
        raio = float(input("Digite o raio do círculo: "))
        if raio < 0:
            print("Erro: O raio não pode ser negativo!")
        else:
            print(f"Área do círculo: {area_circulo(raio):.2f}")
    except ValueError:
        print("Erro: Digite um número válido!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 09 ==========
def situacao_aluno(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

def exercicio_09():
    print("\n--- Exercício 09: Situação do Aluno ---")
    try:
        media = float(input("Digite a média do aluno: "))
        if 0 <= media <= 10:
            print(f"Situação: {situacao_aluno(media)}")
        else:
            print("Erro: A média deve estar entre 0 e 10!")
    except ValueError:
        print("Erro: Digite um número válido!")
    input("\nPressione Enter para continuar...")

# ========== EXERCÍCIO 10 ==========
def area_retangulo(base, altura):
    return base * altura

def exercicio_10():
    print("\n--- Exercício 10: Área do Retângulo ---")
    try:
        base = float(input("Digite a base do retângulo: "))
        altura = float(input("Digite a altura do retângulo: "))
        if base < 0 or altura < 0:
            print("Erro: Base e altura não podem ser negativas!")
        else:
            print(f"Área do retângulo: {area_retangulo(base, altura):.2f}")
    except ValueError:
        print("Erro: Digite números válidos!")
    input("\nPressione Enter para continuar...")

# ========== MENU PRINCIPAL ==========
def menu_principal():
    while True:
        print("\n" + "="*50)
        print("          MENU PRINCIPAL - EXERCÍCIOS")
        print("="*50)
        print("1  - Exercício 01: Conversão de Temperatura")
        print("2  - Exercício 02: Soma e Média")
        print("3  - Exercício 03: Maior e Menor Número")
        print("4  - Exercício 04: Verificar Positivo/Negativo")
        print("5  - Exercício 05: Cálculo de Imposto")
        print("6  - Exercício 06: Calculadora")
        print("7  - Exercício 07: Tabuada com Recursividade")
        print("8  - Exercício 08: Área do Círculo")
        print("9  - Exercício 09: Situação do Aluno")
        print("10 - Exercício 10: Área do Retângulo")
        print("0  - Sair do programa")
        print("="*50)

        opcao = input("Digite o número do exercício desejado: ")

        if opcao == '0':
            print("\nObrigado por usar o programa! Até mais!")
            sys.exit()
        elif opcao == '1':
            exercicio_01()
        elif opcao == '2':
            exercicio_02()
        elif opcao == '3':
            exercicio_03()
        elif opcao == '4':
            exercicio_04()
        elif opcao == '5':
            exercicio_05()
        elif opcao == '6':
            exercicio_06()
        elif opcao == '7':
            exercicio_07()
        elif opcao == '8':
            exercicio_08()
        elif opcao == '9':
            exercicio_09()
        elif opcao == '10':
            exercicio_10()
        else:
            print("Opção inválida! Digite um número de 0 a 10.")

# Executar o programa
if __name__ == "__main__":
    menu_principal()