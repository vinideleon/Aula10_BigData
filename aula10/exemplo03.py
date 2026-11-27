# Crie um algoritmo que receba um valor que calcule o dobro, triplo e quadrado

import random 
import subprocess
from auxiliar.funcoes import dobro, triplo, quadrado


# def dobro(x):
#     r = x * 2
#     return r
# def triplo(x):
#     r = x * 3
#     return r
# def quadrado(x):
#     r = x * x
#     return r


subprocess.run('cls' , shell=True)
num = random.randint(1, 100)
print(f'numero é {num}')

print("""
[2] - Dobro
[3] - Triplo
[4] - Quadrado
""")

opcao = int(input('informe a opção: '))

match opcao:
    case 2:
        resultado = dobro(num)
        # print(f' o dobro é {resultado_dobro}')

    case 3:
        resultado = triplo(num)
        # print(f' o triplo é {resultado_triplo}')

    case 4:
        resultado = quadrado(num)
        # print(f' o quadrado é {resultado_quadrado}')

    case _:
        resultado = 'opção inválida'
        # print('Opção inválida')

print(f'Resultado: {resultado}')
