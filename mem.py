# Passo 1: Mostrar as opções para o usuário
print("--- CALCULADORA SIMPLES ---")
print("1. Somar")
print("2. Subtrair")
print("3. Multiplicar")
print("4. Dividir")

# Passo 2: Receber a escolha da operação
opcao = input("Escolha a operação (1/2/3/4): ")

# Passo 3: Receber os números que serão calculados
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# Passo 4: Fazer o cálculo dependendo da escolha
if opcao == '1':
    resultado = num1 + num2
    print(f"Resultado: {num1} + {num2} = {resultado}")

elif opcao == '2':
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")

elif opcao == '3':
    resultado = num1 * num2
    print(f"Resultado: {num1} * {num2} = {resultado}")

elif opcao == '4':
    # Uma segurança simples para não dividir por zero!
    if num2 != 0:
        resultado = num1 / num2
        print(f"Resultado: {num1} / {num2} = {resultado}")
    else:
        print("Erro: Não é possível dividir por zero!")

else:
    print("Opção inválida! Tente rodar o programa novamente.")