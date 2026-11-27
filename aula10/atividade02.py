# Desenvolva um algoritma que funcione como uma calculadora simples. O programa deverá solicitar dois numeros e permitir que o usuario escolha uma operação matemática entre soma, subtração, multiplicação ou divisão.
# cada operação deverá ser realizada por uma função especifica, que receberá os dois numeros como argumentos e retornará o resultado. Ao final, apresente o resultado da operação escolhida ou informe caso a opção selecionada seja invalida.

# def soma(x, y):
#     r = x + y
#     return r


# def subtracao(x, y):
#     r = x - y
#     return r

    
# def multiplicacao(x, y):
#     r = x * y
#     return r

    
# def divisao(x, y):
#     r = x / y
#     return r

import random 
import subprocess
from auxiliar.operacoes import soma, subtracao, multiplicacao, divisao

num1 = float(input('Informe o primeiro numero: '))
num2 = float(input('informe o segundo numero: '))

print("""
[1] - Soma
[2] - Subtração
[3] - multiplicação
[4] - Divisão
""")

opcao = int(input('informe a opção: '))

match opcao:
    case 1:
        resultado = soma(num1, num2)

    
    case 2:
        resultado = subtracao(num1, num2)


    case 3:
        resultado = multiplicacao(num1, num2)


    case 4:
        resultado = divisao(num1, num2)


    case _:
        resultado = 'opção inválida'

print(f' resultado: {resultado}')