# Estrutura sugerida:
# bilheteira = {
#     "Zona A": {"lotacao": 100, "preco": 20},
#     "Zona B": {"lotacao": 50, "preco": 30}
# }
#
# setlist = [
#     {"nome": "Banda X", "duracao": 60}
# ]

def adicionar_zona(bilheteira, nome, lotacao, preco):
    if nome in bilheteira:
        print("Zona já existe!")
    else:
        bilheteira[nome] = {
            "lotacao": lotacao,
            "preco": preco
        }
def remover_zona(bilheteira, nome):
    if nome in bilheteira:
        del bilheteira[nome]


def adicionar_banda(setlist, nome, duracao):
    banda = {
        "nome": nome,
        "duracao": duracao
    }
    setlist.append(banda)
def pesquisar_zona(bilheteira, nome):
    if nome in bilheteira:
        return bilheteira[nome]
    else:
        return None