def calcula_bonus(v, s):
    b = v * 0.10
    s = s + b
    return b, s


# inicia o código
META = 12000

venda = float(input('informe a venda do vendedor: '))
salario = float(input('informe o salário: '))

if venda >= META:
    # chama a função p/bonus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nValor do Bônus {bonus}')
    print(f'Salário com Bônus R$ {novo_salario}')

else:
    print('Sem Bônus')
    print(f'Salário: R$ {salario}')
