import os

# vamos a crear una lista de 3nombres, profesores, ingreso por user!!

profes_list = []  # lista vacia

for _ in range(3):
    profes_list.append(str(input("Ingrese profe: ")).strip().upper())
    # al usar strip y upper, fijarse que este en el () de imput

print(profes_list)
profes_list.sort()  # ordenamos alfabeticamente los elementos de la lista
print(profes_list)
