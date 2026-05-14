# Função: vender_bilhete
import dados_festival

def vender_bilhete(bilheteira, nome, qtd):
    if nome in bilheteira:
        if bilheteira[nome]["lotacao"] >= qtd:
            bilheteira[nome]["lotacao"] -= qtd
            return True
        else:
            return False  # não há lugares suficientes
    return False  # zona não existe

def devolver_bilhete(bilheteira, nome, qtd):
    if nome in bilheteira:
        bilheteira[nome]["lotacao"] += qtd
        return True
    return False  # zona não existe

def calcular_valor_compra(bilheteira, nome, qtd):
    if nome in bilheteira:
        preco = bilheteira[nome]["preco"]
        return preco * qtd
    return 0  # zona não existe

# Função: verificar_disponibilidade
def verificar_disponibilidade(bilheteira, nome, qtd):
    if nome in bilheteira:
        return bilheteira[nome]["lotacao"] >= qtd
    return False
