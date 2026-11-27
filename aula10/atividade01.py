# o pescador João, que atua na região costeira de santa catarina, procurou sua empresa de tecnologia para resolver uma necessidade que ele enfrenta no dia a dia. De acordo com o regulamentode pesca do estado, a quantidade maxima permitida
# de peixes por dia é de 100 quilos. quando esse limite é ultrapassado, o pescador deve pagar uma multa de R$ 4,00 por quilo excedente. João precisa de um programa simples, que ele possa usar no celular para informar o peso total de peixes
# pescados no dia, e assim verificar se haverá multa ou não. Caso ultrapasse o limite, o sistema deve calcular o valor da multa automaticamente. Requisitos: crie um algoritmo que: Receba o peso total de peixes pescados no dia ;
# verifique se houve excesso; calcule e retorne o valor da multa, se houver; mostre a mensagem correspondente na tela. 

#-------------------------------FORMA QUE EU FIZ----------------------------------------------------

# def  multa(p):
#     m = (p - KG) * 4
#     return m


# KG = 100

# peso = float(input('informe a quantidade em KG de peixe pescados hoje: '))


# if peso > KG:
#     valor_multa = multa(peso)
#     print(f'\nVocê ultrapassou o limite diario de 100 KG e terá que pagar uma multa: {valor_multa}')

# else:
#     print('Você está dentro do limite diario ')


# ------------------------------------CORREÇÂO EM SALA ---------------------------------
def calcula_multa(e):
    m = e * MULTA
    return m


MULTA = 4
LIMITE = 100

peso = float(input('Informe o peso:  '))

if peso > LIMITE:
    excedente = peso - LIMITE
    multa = calcula_multa(excedente)

    print(f'você ultrapssou em {excedente} Kilos. \nO valor da Multa é R$: {multa}')

else:
    print('Não há multa')