from typing import Sequence


def pesquisa_binaria(lista:Sequence[int],item:int):
    baixo = 0
    alto = len(lista) - 1

    while baixo <= alto:
        meio = int((baixo + alto)/2)
        chute = lista[meio] 
        if chute == item:
            return meio
        if chute > item:
            alto = meio - 1
        else:
            baixo = meio + 1
    return None
    
minha_lista = [1,2,3,5,6,7,9,12,56,89]
print(pesquisa_binaria(minha_lista,12))           
