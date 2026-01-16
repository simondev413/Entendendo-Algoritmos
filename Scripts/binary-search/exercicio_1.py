from typing import Sequence

agenda_type = Sequence[list[str]]

def encotrar_numero_telefone(agenda:agenda_type,nome:str):
    inicio = 0
    fim = len(agenda) - 1
    while inicio <= fim:
        meio = (inicio + fim)//2
        chute = agenda[meio]
        if chute[0] == nome:
            return chute
        if chute[0] > nome:
            fim = meio - 1  
        else:
            inicio = meio + 1  
        
    return 'Nome não encontrado'
         

minha_agenda = [
    ['aguinaldo','98952132'],
    ['ana','93333333'],
    ['dev','9565625'],
    ['edu','92989656'],
    ['simon','92356565'],
]

print(encotrar_numero_telefone(minha_agenda,'edu'))

