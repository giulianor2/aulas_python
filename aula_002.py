def efetuar_operacoes(n1, n2, op):
    '''
        Essa função executa uma das 4 operações matemáticas
        Uso: Passar os valores e qual operação matemática será usada
        
        exemplo: resultado = efetuar_operacoes(n1, n2, operacao)
    '''
    
    if op == "+":
        resultado = n1 + n2
    elif op == "-":
        resultado = n1 - n2
    elif op == "*":
        resultado = n1 * n2
    elif op == "/":
        resultado = n1 / n2
    else:
        resultado = "Operador inválido."
        
    return resultado


numero_1 = float(input("Digite o primeiro número............................: "))
numero_2 = float(input("Digite o outro número...............................: "))

operacao = input("Digite um operador para realizar o cálculo: +,-,*,/.: ")

res = efetuar_operacoes(numero_1, numero_2, operacao)

print(f"O resultado da operação {operacao} é: {res}")
