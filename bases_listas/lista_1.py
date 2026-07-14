# Una coleccion es un grupo de datos, en Python existen distintas colecciones
# ej: listas, diccionarios, conjuntos, etc

# Las listas son colecciones dinamicas
verduras = []  # lista vacia
# index -->      0          1         2
verduras = ["zanahoria", "tomate", "palta"]
print(verduras)

# podemos recorrer los elementos

for k in verduras:
    print(k)

# ---------------------------------------------------------
print("\n Podemos agregar un elemento usando append")
verduras.append("papas")
print(verduras)

print("\n Podemos insertar un elemento usando insert")
verduras.insert(1, "lechuga")
print(verduras)

print("\n Podemos eliminar un elemento usando pop")
# pop elimina por posicion (index)
verduras.pop(3)  # aqui elimina el elemento en la posicion 3 (4 en ya que parte en 0)
print(verduras)
verduras.pop()  # pop vacio elimina el ultimo elemento en la lista
print(verduras)
