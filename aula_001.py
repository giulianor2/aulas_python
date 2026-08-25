numero_1 = float(input("Digite o primeiro número............................: "))
numero_2 = float(input("Digite o outro número...............................: "))

operacao = input("Digite um operador para realizar o cálculo: +,-,*,/.: ")

resultado = 0.0

if operacao == "+":
    resultado = numero_1 + numero_2
elif operacao == "-":
    resultado = numero_1 - numero_2
elif operacao == "*":
    resultado = numero_1 * numero_2
elif operacao == "/":
    resultado = numero_1 / numero_2
else:
    print("Operador inválido.")
 
print(f"O resultado da operação {operacao} é: {resultado}")
