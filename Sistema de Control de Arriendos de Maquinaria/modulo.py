#Funciones
#funcion de leer_opcion
def leer_opcion():
    try:
        opcion=int(input("Ingrese una opcion: "))
        return opcion
    except ValueError:
        #si el usuario pone texto activara el ValueError y devolvera un 0, lo que activara la opcion de "opcion invalida" en el menu
        return 0

def ganancia_por_categoria(categoria, maquinas, arriendos):
    total_ganancias=0
    encontrado=False
    
    for codigo, datos in maquinas.items():
        if datos[1].lower() == categoria.lower():
            total_ganancias+=arriendos[codigo][1]
            encontrado=True
    return encontrado, total_ganancias

def buscar_por_tarifa(tarifa_min, tarifa_max, maquinas):
    lista_filtrada=[]
    for codigo, datos in maquinas.items():
        costo_dia = datos[2]
        disponibilidad = datos[3]
        if tarifa_min <= costo_dia <= tarifa_max and disponibilidad == True:
            lista_filtrada.append(f"{datos[0]} -- {codigo}")
    lista_filtrada.sort()
    return lista_filtrada

def buscar_maquina(codigo, maquinas):
    if codigo.upper()in maquinas: # Evaluamos de forma segura si el código está en las llaves del diccionario
        return True
    return False
def actualizar_tarifa(codigo, nueva_tarifa, maquinas): 
    maquinas[codigo][2] = nueva_tarifa # Entramos a la máquina por su ID y modificamos su costo diario (índice 2)

def registrar_maquina(codigo, nombre, categoria, costo, maquinas, arriendos):
    # 1. Creamos el registro en el diccionario maquinas
    # Guardamos la lista con True (disponible por defecto)
    maquinas[codigo]=[nombre, categoria, costo, True]
    
    # 2. Creamos el registro en el diccionario arriendos
    # Inicializamos en 0 días y $0 pesos acumulados
    arriendos[codigo]=[0, 0]

def eliminar_maquina(codigo, maquinas, arriendos):
    # Pasamos a mayúsculas para asegurar que borre la clave exacta
    id_maquina = codigo.upper()
    
    # Borramos directamente de ambos diccionarios
    del maquinas[id_maquina]
    del arriendos[id_maquina]
