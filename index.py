matriz = [[3, 7], [2, 5], [-1, -1],[4, 9]]

def somatoria(valores):
    soma = 0
    for valor in valores:
        soma = soma + valor
    return soma

def transpor(matriz):
    matrizNova = []
    i = 0
    for linha in matriz:
        j = 0
        for coluna in linha:
            if(i == 0):
                matrizNova.append([coluna])
            else:
                matrizNova[j].append(coluna)
            j = j + 1  
        i = i + 1
    return matrizNova

print(transpor(matriz))