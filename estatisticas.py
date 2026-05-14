def calcular_receita_total(bilheteira):
    total = 0
    
    for valor in bilheteira.values():
        total += valor["preco"]
    
    return total

# Soma os minutos de todas as bandas
def calcular_duracao_total(setlist):
    total = 0
    for banda in setlist:
        print(banda)
        total += banda["duracao"]
    return total


# Devolve o nome da zona que rendeu mais dinheiro
def obter_zona_mais_lucrativa(bilheteira):
    return max(bilheteira, key=bilheteira.get)


# Devolve o nome da zona que rendeu mais dinheiro
def obter_zona_mais_lucrativa(bilheteira):
    return max(bilheteira, key=bilheteira.get)

