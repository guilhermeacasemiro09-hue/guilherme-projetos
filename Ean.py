# Gerador de EAN-13
import random

def calcular_dv(numero):
    soma = 0
    
    for i, digito in enumerate(numero):
        n = int(digito)
        
        if i % 2 == 0:
            soma += n
        else:
            soma += n * 3
    
    dv = (10 - (soma % 10)) % 10
    return dv


def gerar_eans(quantidade):
    prefixo = "789"
    eans = set()  # evita repetidos

    while len(eans) < quantidade:
        numero_aleatorio = random.randint(100000000, 999999999)  # evita muitos zeros
        numero_base = prefixo + str(numero_aleatorio)
        
        dv = calcular_dv(numero_base)
        ean13 = numero_base + str(dv)
        
        eans.add(ean13)

    return list(eans)


# quantidade que você quer gerar
quantidade = 1

lista_eans = gerar_eans(quantidade)

for ean in lista_eans:
    print(ean)
