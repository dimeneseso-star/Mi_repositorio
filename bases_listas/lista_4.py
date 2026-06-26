# vamos a crear una lista con 100 notas entre 1 y 7
# y luego vamos a determinar la cantidad de rojos (<4) y de azules (>4)

import os
import random

notas_list = []
contador_rojo = 0
contador_azul = 0
azules = 0
rojos = 0
nota = 0

for _ in range(100):  # aqui recorremos por posicion
    notas_list.append(random.randint(1, 7))

print(notas_list)

# determina la cantidad de rojos y azules

for k in range(100):  # Por k en rango de 100
    if notas_list[k] >= 4:  # si k en notas_list es >= 4 --> contador azul aumenta en 1
        contador_azul += 1
    else:
        contador_rojo += (
            1  # contrario k en notas_list es <= 4 --> contador rojo aumenta en 1
        )

print(f" Rojos: {contador_rojo}   Azules: {contador_azul}")

# determina la cantidad de notas azules y rojas

for nota in notas_list:  # aqui recorremos por cada elemento en la lista
    if nota >= 4:
        azules += 1
    else:
        rojos += 1

print(f" Rojos: {rojos}   Azules: {azules}")
