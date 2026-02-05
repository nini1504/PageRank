import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

#montando o grafo direcionado
g = nx.DiGraph()
g.add_nodes_from(["A", "B", "C", "D"])
g.add_edge("B", "A")
g.add_edge("B", "C")
g.add_edge("C", "A")
g.add_edge("D", "A")
g.add_edge("D", "B")
g.add_edge("D", "C")

#configuracoes para a geracao da imagem do grupo
options = {
    'node_color': 'blue',
    'node_size': 1000,
    'width': 1,
    'arrowstyle': '-|>',
    'arrowsize': 20,
}

#apenas para geracao da imagem do grafo
npos = nx.circular_layout(g, scale=1)
nx.draw(g, pos=npos, with_labels=True, **options, arrows=True)
plt.show()

matA = nx.to_numpy_array(g) #formacao da matriz de adjacencia a partir do grafo
print("Matriz ligacoes:")
print(matA)

# Passando agora para a matriz de Probabilidade
nLinhas = 4
matP = np.zeros((nLinhas, nLinhas))  # Matriz de transicao preenchida de zeros
for i in range(0, nLinhas):
    somaLinha = 0
    for j in range(0, nLinhas):
        somaLinha += matA[i][j]  # soma todos elementos da linha i
    for j in range(0, nLinhas):
        if somaLinha > 0:  # se tiver link de saida
            matP[j][i] = matA[j][i] / somaLinha
        else:  # trata as page dangling
            matP[j][i] = 1 / nLinhas

print("\nMatriz de probabilidades com base nas ligacoes:")
print(matP)

# Agora calculamos a mat com probabilidades de um usuario saltar
# de uma pagina para outra incorporando os links e os saltos
matFinal = np.zeros((nLinhas, nLinhas))
d = 0.85
for i in range(0, nLinhas):
    for j in range(0, nLinhas):
        matFinal[i][j] = d * matP[i][j] + (1 - d) / nLinhas

print("Matriz de probbilidades de transicao:")
print(matFinal)

# calculo do PageRank
iteracoes = 100
tolerancia = 1e-6

# Passo 1: inicializacao do vetor de PageRank (r)
# Cada pagina comeca com a mesma probabilidade
r = np.full((nLinhas, 1), 1 / nLinhas)
print("R:")
print(r)

# Loop para o calculo iterativo
for i in range(iteracoes):
    # Passo 2: Multiplica o vetor de PageRank pela matriz de transicao (matFinal)
    r_novo = matFinal.T @ r

    # Passo 3: Normaliza o vetor para que a soma seja = 1
    r_novo /= np.sum(r_novo)
    print("r_novo")
    print(r_novo)
    

    # Passo 4: Verifica a convergencia
    if np.sum(np.abs(r_novo - r)) < tolerancia:
        print(f"\nConvergiu na iteracao {i + 1}")
        break

    r = r_novo

# O vetor 'resultado' agora contem o PageRank final
resultado = r.flatten() # Converte matriz p vetor
print("Vetor apos o flatten:")
print(resultado)

# Impressao dos resultados
print("\nPontuacoes do PageRank:")
for i in range(0, nLinhas):
    print(f"Pagina {chr(65+i)}: {resultado[i]:.4f}")


# Reorganiza o grafo de acordo com as pontuacoes
npos = nx.circular_layout(g, scale=1)
s = resultado * 10000
nx.draw(g, pos=npos, with_labels=True, node_size=s, arrows=True)
plt.draw()
plt.show()