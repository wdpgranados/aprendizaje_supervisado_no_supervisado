# APRENDIZAJE SUPERVISADO (CLASIFICACIÓN)

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Datos (edad, salario)
X = [
    [22, 2000],
    [25, 2500],
    [47, 5000],
    [52, 6000],
    [46, 5500],
    [56, 6500]
]

# 0 = No compra
# 1 = Compra
y = [0, 0, 1, 1, 1, 1]

# Dividir datos
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)


# Entrenar modelo
model = LogisticRegression()
model.fit(X_train, y_train)


# Predecir
y_pred = model.predict(X_test)

print("precisión del modelo:", accuracy_score(y_test, y_pred))

#cliente
nuevo_dato =[[50,8000]]

prediccion = model.predict(nuevo_dato)
probabilidad = model.predict_proba(nuevo_dato)

print("datos:", nuevo_dato)

if prediccion[0] == 1:
    print("compra")
else:
    print("no compra")


