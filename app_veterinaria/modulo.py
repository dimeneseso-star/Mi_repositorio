#Funcion para saber el costo total por especie
#definir costo_por_especie usando especie, mascota, clinico
def costo_por_especie(especie ,mascotas, clinico):
    total_especie=0
    encontrado = False # --> Si total de especie es 0 encontrado sera False
    for codigo, datos in mascotas.items(): # --> Por codigo (ej: M101), datos(posicion de slot de variables) en biblioteca mascota en sus items (slot de variables)
        if datos[1].lower() == especie.lower(): # --> Si dato esta en posicion 1 de la biblioteca(en minuscula) es igual a especie(en minuscula) 
            total_especie +=clinico[codigo][1] # --> total de especie se suma asi mismo con Costo_tratamiento(clinico en codigo puesto en el slot 1 = Costo_tratamiento)
            encontrado = True 
# Lo que hace esta funcion es:
#Si no hay de la especie puesta por el usuario en la lista, arrojara False
#(Bucle de recorrido): Usando el ID de cada mascota, sacaremos su variable almacenada en la biblioteca mascota
#Si la variable en la posicion 1 (especie) de la biblioteca mascota es igual a la puesta por el usuario (ambas en minuscula)
#total de especies se sumara con la variable en la posicion 1 (costo_tratamiento) de la biblioteca clinica
#Y encontrado arrojara True
#Lo que al final nos arrojara el costo de todas las mascotas con la misma especie que la puesta por el usuario
    return encontrado, total_especie

def buscar_por_edad (edad_min, edad_max, mascotas):
    lista_filtrada = []
    for codigo, datos in mascotas.items():
        edad = datos[2]
        alta_medica =  datos[3]
        if edad_min <= edad <= edad_max and alta_medica == False:
            lista_filtrada.append(f"{datos[0]}--{codigo}")
    lista_filtrada.sort()
    return lista_filtrada