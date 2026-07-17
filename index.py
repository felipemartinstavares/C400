import math
import os
import msvcrt
import random
matriz = [[1, 7], [2, 5], [-1, -1],[4, 9]]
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
def somatoriasXY(matriz):
    matrizSomatorias = []
    matriztrans = transpor(matriz)
    matrizSomatorias.append(somatoria(matriztrans[0]))
    matrizSomatorias.append(somatoria(matriztrans[1]))
    tempXY = []
    i = 0
    for linha in matriztrans:
        temporario = []
        j = 0
        for coluna in linha:
            temporario.append(coluna * coluna)
            if(i == 0):
                tempXY.append(matriz[j][i])
            else:
                tempXY[j] = tempXY[j] * matriz[j][i] 
            j += 1
        matrizSomatorias.append(somatoria(temporario))
        i += 1
    matrizSomatorias.append(somatoria(tempXY))
    return matrizSomatorias
def valorN(matriz):
    matrizTrans = transpor(matriz)
    N = matrizTrans[0].__len__()
    return N
def correlacao(somatorias, n):
    resultado = (n * somatorias[4] - somatorias[0] * somatorias[1]) / (math.sqrt(n * somatorias[2] - somatorias[0] ** 2) * math.sqrt(n * somatorias[3] - somatorias[1] ** 2)) 
    return resultado
def angular(somatorias, n):
    angularValor = (n * somatorias[4] - somatorias[0] * somatorias[1]) / (n * somatorias[2] - somatorias[0] ** 2)
    return angularValor
def intercepto(somatorias, n):
    intercepto = (somatorias[1] - angular(somatorias, n) * somatorias[0]) / n
    return intercepto
def geradorCordenadas():
    cordenadas = []
    for _ in range(5):
        x = random.randint(-5, 5)
        y = random.randint(-5, 5)
        cordenadas.append([x, y])
    return cordenadas
def cls():
    os.system("cls")
cls()
matrizCordenada = geradorCordenadas()
print(matrizCordenada)
print(angular(somatoriasXY(matrizCordenada), valorN(matrizCordenada)), intercepto(somatoriasXY(matrizCordenada), valorN(matrizCordenada)))

# altura = int(15)
# largura = int(201)
# transMatriz = transpor(matriz)
# maiorX = transMatriz[0][0]
# menorX = transMatriz[0][0]
# maiorY = transMatriz[1][0]
# menorY = transMatriz[1][0]
# i = 0
# for coluna in transMatriz:
#     for linha in coluna:
#         if(maiorX < linha and i == 0):
#             maiorX = linha
#         if(maiorY < linha and i == 1):
#             maiorY = linha
#         if(menorX > linha and i == 0):
#             menorX = linha
#         if(menorY > linha and i == 1):
#             menorY = linha
#     i += 1        
# cls()
# for i in range(altura):
#     linha = ""
#     for j in range(largura):
#         linha = linha + "."
#     print(linha)
