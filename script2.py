# APRENDIZAJE NO SUPERVISADO (CLUSTERING)

from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Datos (edad, gasto anual)
X = [
    [22, 200],
    [25, 250],
    [47, 500],
    [52, 600],
    [23, 220],
    [48, 520]
]

# Modelo
kmeans = KMeans(n_clusters=2)
kmeans.fit(X)

# Resultados
labels = kmeans.labels_

print("Cluster", labels)

plt.scatter([i[0] for i in X], [i[1] for i in X], c=labels)
plt.xlabel("Edad")
plt.ylabel("Gasto anual")
plt.show()