import matplotlib.pyplot as plt

#matriz = [[1,2,3], [5,6,7], [9,10,11], [13,14,15]]
#plt.imshow(matriz, 'magma')
#plt.colorbar()
#plt.show()

'''print(matriz[0])
print(type(matriz[0]))
print(matriz[0][1])'''

'''
matriz = [[1,2,3], [5,6,7], [9,10,11], [13,14,15]]
for i in range(len(matriz)):
    for j in range(len(matriz[0])):
        print(f"matriz[{i}][{j}] = {matriz[i][j]}")


linhas = 10
colunas = 15
matriz = []
for i in range(linhas):
    lista = []
    for j in range(colunas):
        lista.append(0)
    matriz.append(lista)
    print(matriz)
'''



def cria_matriz(linhas, colunas):
    matriz = []
    for i in range(linhas):
        lista = []
        for j in range(colunas):
            lista.append(0)
        matriz.append(lista)
    return matriz

def mostra_matriz(matriz):
    for linha in matriz:
        print(linha)
    return


#teste = cria_matriz(100,100)
#mostra_matriz(teste)
#plt.imshow(teste, 'magma')
#plt.show()


def plot_matriz(matriz):
    plt.imshow(matriz, 'hot')
    plt.colorbar()
    plt.show()

#teste = cria_matriz(1000, 1000)
#plot_matriz(teste)

'''teste = cria_matriz(3, 3)
mostra_matriz(teste)


diagonal = cria_matriz(10,10)

for i in range(len(diagonal)):
    for j in range(len((diagonal[0]))):
        if i == j:
            diagonal[i][j] = 1

for i in range(len(diagonal)):
    diagonal[i][i] = 1
plot_matriz(diagonal)




contra_diagonal = cria_matriz(10, 10)
for i in range(len(contra_diagonal)):
    for j in range(len(contra_diagonal[0])):
        if i + j == len(contra_diagonal) - 1:
            contra_diagonal[i][j] = 1
plot_matriz(contra_diagonal)

for i in range(len(contra_diagonal)):
    contra_diagonal[i][len(contra_diagonal) - 1 - i] = 1
plot_matriz(contra_diagonal)'''


'''
xadrez = cria_matriz(6, 6)
for i in range(len(xadrez)):
    for j in range(len(xadrez[0])):
        if i % 2 == 1:
                if j % 2 == 0:
                    xadrez[i][j] = 1
        else:
                if j % 2 == 1:
                    xadrez[i][j] = 1

print(xadrez)


for i in range(len(xadrez)):
    for j in range(len(xadrez[0])):
        if i % 2 == j % 2:
            xadrez[i][j] = 0
        else:
            xadrez[i][j] = 1

print(xadrez)
plot_matriz(xadrez)
'''



circunferencia = cria_matriz(2000, 2000)
raio = len(circunferencia) / 2
for i in range(len(circunferencia)):
    for j in range(len(circunferencia[0])):
        if (i - raio) ** 2 + (j - raio) ** 2 <= raio ** 2:
            circunferencia[i][j] = i+j
        else:
            circunferencia[i][j] = 0

print(circunferencia)
plot_matriz(circunferencia)