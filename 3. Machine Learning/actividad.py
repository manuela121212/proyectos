from sklearn.tree import DecisionTreeClassifier, plot_tree # modelo árbol de decisión
from sklearn.model_selection import train_test_split # divide el conjunto de datos en entrenamiento y prueba
import matplotlib.pyplot as plt # para graficar
import numpy as np # matrices de datos
from sklearn.metrics import accuracy_score # accuracy_score para calcular la precisión del modelo

# Características de las frutas (peso, tamaño, color, textura)
X = np.array([
    [100, 6, 1, 0],  #manzana
    [150, 7, 0, 1],  #naranja
    [200, 8, 0, 0],  #sandía
    [120, 6, 1, 0],  #manzana
    [180, 7, 0, 1],  #naranja
    [210, 8, 0, 0],  #sandía
    [130, 6, 1, 0],  #manzana
    [160, 7, 0, 1],  #naranja
])

y = np.array(['manzana', 'naranja', 'sandia', 'manzana', 'narajna', 'sandia', 'manzana', 'naranja'])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=11)

# Creamos el modelo del árbol de decisión
modelo = DecisionTreeClassifier()

# Entrenamos el modelo con fit, que es un método de la clase DecisionTreeClassifier
modelo.fit(X_train, y_train)

# Hacemos predicciones
y_pred = modelo.predict(X_test)

# Evaluamos el modelo
precision = accuracy_score(y_test, y_pred)
print(f'Precisión del modelo: {precision * 100:.2f}%')

# Graficar el árbol de decisión
plt.figure(figsize=(12,8)) 
plot_tree(
    modelo, 
    feature_names=['peso', 'tamaño', 'color', 'textura'],
    class_names= modelo.classes_,
    filled=True,
    rounded=True,
    fontsize=10
)
plt.show()

# Predicción manual
print('Predicción manual')
peso = int(input('Ingrese el peso de la fruta (100-230): '))
tamaño = int(input('Ingrese el tamaño de la fruta (6-9): '))
color = int(input('Ingrese el color de la fruta: (0-1)'))
textura = int(input('Ingrese la textura de la fruta (0-1): '))

nueva_fruta = np.array([[peso], [tamaño], [color], [textura]])
nueva_fruta_add = np.append(nueva_fruta)