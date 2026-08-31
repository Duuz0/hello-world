# Importação das bibliotecas necessárias
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

X = [
        [1, 5],
        [2, 4],
        [2, 3],
        [3, 3],
        [4, 2],
        [5, 1],
        [6, 0],
        [7, 0],
        [2, 2],
        [3, 1],
        [4, 1],
        [5, 0],
        [1, 4],
        [2, 5],
        [6, 1],
        [7, 1],
        [3, 2],
        [4, 3],
        [5, 2],
        [6, 2]
    ]

y = [0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]


X_treino, X_teste, y_treino, y_teste = train_test_split(

X, y, test_size=0.33, random_state=42)


modelo = DecisionTreeClassifier(random_state=42)


modelo.fit(X_treino, y_treino)
previsoes = modelo.predict(X_teste)
# Cálculo da acurácia.

acuracia = accuracy_score(y_teste, previsoes)


print("Previsões:", previsoes)

print("Valores reais:", y_teste)

print("Acurácia:", acuracia)
'''# A acurácia indica a porcentagem de previsões corretas

# realizadas pelo modelo em relação aos dados de teste.

# Separação dos pontos por classe
horas_aprovados = []
faltas_aprovados = []
horas_reprovados = []
faltas_reprovados = []
for i in range(len(X)):
        if y[i] == 1:
                horas_aprovados.append(X[i][0])
                faltas_aprovados.append(X[i][1])
        else:
                horas_reprovados.append(X[i][0])
                faltas_reprovados.append(X[i][1])
plt.scatter(horas_aprovados, faltas_aprovados,
        color="green", label="Aprovado")
plt.scatter(horas_reprovados, faltas_reprovados,
        color="red", label="Reprovado")
plt.xlabel("Horas de estudo")
plt.ylabel("Número de faltas")
plt.title("Distribuição dos alunos")
plt.legend()
plt.show()
'''
horas_aprovados = []

faltas_aprovados = []


horas_reprovados = []

faltas_reprovados = []


for i in range(len(X)):
        if y[i] == 1:
                horas_aprovados.append(X[i][0])
                faltas_aprovados.append(X[i][1])
        else:
                horas_reprovados.append(X[i][0])
                faltas_reprovados.append(X[i][1])

plt.scatter(horas_aprovados, faltas_aprovados,
        color="green", label="Aprovado")
plt.scatter(horas_reprovados, faltas_reprovados,
        color="red", label="Reprovado")
plt.xlabel("Horas de estudo")
plt.ylabel("Número de faltas")
plt.title("Distribuição dos alunos")
plt.legend()
plt.show()