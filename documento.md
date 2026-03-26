# Introducción a Machine Learning con Scikit-Learn

Este documento explica dos ejemplos fundamentales de aprendizaje automático (Machine Learning) utilizando la librería `scikit-learn` en Python. Los ejemplos cubren las dos categorías principales: **Aprendizaje Supervisado** y **Aprendizaje No Supervisado**.

---

## 1. Aprendizaje Supervisado (Clasificación)

En este primer bloque, utilizamos **Regresión Logística** para predecir si un cliente realizará una compra o no basándonos en su edad y salario.

### ¿Qué es?
El aprendizaje supervisado implica entrenar un modelo con datos que ya tienen una etiqueta conocida (en este caso, `0` para No Compra y `1` para Compra). El objetivo es que el modelo aprenda la relación entre las características (edad, salario) y la etiqueta para predecir resultados futuros.

### Paso a paso del código:

1.  **Importación de librerías:**
    *   `train_test_split`: Para dividir los datos en entrenamiento y prueba.
    *   `LogisticRegression`: El algoritmo de clasificación elegido.
    *   `accuracy_score`: Para medir qué tan preciso fue el modelo.

2.  **Preparación de Datos:**
    *   `X`: Contiene las características (edad y salario).
    *   `y`: Contiene las etiquetas objetivas (0 o 1).

3.  **División de Datos:**
    *   `train_test_split(X, y, test_size=0.2)`: Separa el 80% de los datos para entrenar al modelo y el 20% restante para evaluar su rendimiento con datos que nunca ha visto.

4.  **Entrenamiento:**
    *   `model.fit(X_train, y_train)`: El algoritmo analiza los datos de entrenamiento para encontrar el patrón que separa a los compradores de los no compradores.

5.  **Predicción y Evaluación:**
    *   `model.predict(X_test)`: El modelo intenta adivinar las etiquetas del conjunto de prueba.
    *   `accuracy_score`: Compara las predicciones con los valores reales para dar un porcentaje de precisión.

6.  **Predicción en Nuevo Cliente:**
    *   Se introduce un nuevo dato `[[50, 8000]]`.
    *   `model.predict`: Decide si compra (1) o no (0).
    *   `model.predict_proba`: Muestra la probabilidad porcentual de cada clase.

---

## 2. Aprendizaje No Supervisado (Clustering)

En este segundo bloque, utilizamos el algoritmo **K-Means** para agrupar clientes basándonos en su edad y gasto anual, sin saber de antemano a qué grupo pertenecen.

### ¿Qué es?
El aprendizaje no supervisado trabaja con datos que **no tienen etiquetas**. El objetivo es encontrar estructuras o patrones ocultos en los datos. En este caso, queremos segmentar a los clientes en grupos similares (clusters).

### Paso a paso del código:

1.  **Importación de librerías:**
    *   `KMeans`: El algoritmo de agrupamiento.
    *   `matplotlib.pyplot`: Para visualizar los resultados en un gráfico.

2.  **Preparación de Datos:**
    *   `X`: Contiene las características (edad y gasto anual). No hay variable `y` porque no hay etiquetas previas.

3.  **Configuración del Modelo:**
    *   `KMeans(n_clusters=2)`: Le indicamos al algoritmo que queremos encontrar **2 grupos** distintos dentro de los datos.

4.  **Ajuste (Fitting):**
    *   `kmeans.fit(X)`: El algoritmo calcula los centroides y asigna cada punto de datos al cluster más cercano.

5.  **Resultados:**
    *   `kmeans.labels_`: Nos devuelve una lista indicando a qué cluster (0 o 1) pertenece cada cliente original.

6.  **Visualización:**
    *   `plt.scatter`: Crea un gráfico de dispersión donde los puntos se colorean según el cluster al que fueron asignados, permitiendo ver visualmente la segmentación.

---

## Diferencias Clave entre los Ejemplos

| Característica | Aprendizaje Supervisado (Ejemplo 1) | Aprendizaje No Supervisado (Ejemplo 2) |
| :--- | :--- | :--- |
| **Datos** | Tienen etiquetas conocidas (Compra/No Compra) | No tienen etiquetas (Solo datos brutos) |
| **Objetivo** | Predecir un resultado futuro | Encontrar patrones o agrupaciones |
| **Algoritmo** | Regresión Logística | K-Means |
| **Evaluación** | Se compara con la realidad (Accuracy) | Se analiza la coherencia de los grupos |

---



