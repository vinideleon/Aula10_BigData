# Desenvolva um algoritma que funcione como uma calculadora simples. O programa deverá solicitar dois numeros e permitir que o usuario escolha uma operação matemática entre soma, subtração, multiplicação ou divisão.
# cada operação deverá ser realizada por uma função especifica, que receberá os dois numeros como argumentos e retornará o resultado. Ao final, apresente o resultado da operação escolhida ou informe caso a opção selecionada seja invalida.


# Importando Bibliotecas
import random # Numeros aleatorios
import subprocess # Limpa processos Processos


def soma(x, y):
    r = x + y
    return r


def subtracao(x, y):
    r = x - y
    return r

    
def multiplicacao(x, y):
    r = x * y
    return r

    
def divisao(x, y):
    r = x / y
    return r

# INICIO
# num1 = float(input('Informe o primeiro numero: '))
# num2 = float(input('informe o segundo numero: '))


subprocess.run('cls', shell=True)
num1 = random.randint(10, 100)
num2 = random.randint(1, 10)
print(f'numero {num1} e numero {num2}')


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