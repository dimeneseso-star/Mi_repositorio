import os

# lista
registro_autos_list = []


# -----------------------------------------------------------------------------------------------
# funciones de validacion
# regla, "la marca y el modelo no pueden quedar vacio"
def validar_texto_vacio(texto):
    if len(texto.strip()) > 0:
        return True
    else:
        print("ERROR, no puede estar vacio")
        return False


# ---------------------------------------------------------------------------------------------------
def validar_año(año):
    if año <= 0:
        return False
    elif año == " ":
        return False
    else:
        return True


# ---------------------------------------------------------------------------------------------------
def validar_precio(precio):
    if precio > 0:
        return True
    else:
        print("ERROR, no puede ser 0 o menor")
        return False


# ---------------------------------------------------------------------------------------------------
def validar_usado(es_usado):
    if es_usado in ["S", "N"]:
        return True
    else:
        print("ERROR, es valido S o N")  # primero mensaje luego return false
        return False


# ---------------------------------------------------------------------------------------------------
def validar_patente(patente):
    if len(patente.strip()) != 6:
        print("ERROR, debe tener 6 caracteres")
        return False

    # vamos a dividir la patente en 2 partes, el primero seran las letras y el segundo los n°
    parte_1 = patente[:4]  # letras
    parte_2 = patente[4:]  # numeros

    if not parte_1.isalpha():  # todos los caracteres deben ser letras
        print("ERROR, no tiene letras al inicio")
        return False
    if not parte_2.isdigit():  # todos los caracteres deben ser numeros
        print("ERROR, no tiene numero las final")
        return False
    # si pasa todas las reglas anteriores en patente
    return True


# ------------------------------------------------------------------------------------------------
# funcion para buscar autos
def imprimir_auto(auto):
    es_usado = "Si" if auto["usado"] == True else "No"
    print(f"""
    ----------------------------------------------------
    Patente: {auto["patente"]}
    Marca: {auto["marca"]}
    Modelo: {auto["modelo"]}
    Año: {auto["año"]}
    Usado: {auto["usado"]}
    Precio ${auto["precio"]}""")


# ------------------------------------------------------------------------------------------------
# funcion para listar autos
def listar_autos():
    # primero pregutamos si hay datos
    if len(registro_autos_list) == 0:
        print("NO hay registros en la base de datos")
    else:
        for auto in registro_autos_list:
            imprimir_auto(auto)  # llama a la lista de datos de la funcion imprimir_auto


# ---------------------------------------------------------------------------------------------------
# funcion buscar auto por marca
def buscar_marca():
    marca = str(input("Ingrese marca del auto: ")).strip()
    while not validar_texto_vacio(marca):
        marca = str(input("Ingrese marca del auto: ")).strip()
    # flag
    encontrado = False
    for auto in registro_autos_list:
        if auto["marca"] == marca:
            encontrado = True
            imprimir_auto(auto)
    if encontrado == False:
        print("No hay autos de tal marca")


# ---------------------------------------------------------------------------------------------------
# funcion buscar por rango de precios
def buscar_rango_precio():
    rango_max = int(input("Ingrese rango maximo: "))
    rango_min = int(input("Ingrese rango minimo: "))
    # flag
    encontrado = False
    for auto in registro_autos_list:
        if rango_min <= auto["precio"] <= rango_max:
            encontrado = True
            imprimir_auto(auto)
    if encontrado == False:
        print("No hay registros en esos rangos de precios")


# ---------------------------------------------------------------------------------------------------
# funcion eliminar registro auto
def eliminar_registro_auto():
    patente = str(input("Ingrese su patente: ")).strip().upper()
    while not validar_patente(patente):
        patente = str(input("Ingrese su patente: ")).strip().upper()
    # flag
    encontrado = False
    for auto in registro_autos_list:
        if auto["patente"] == patente:
            encontrado = True
            registro_autos_list.remove(auto)
            print("Registro de auto eliminado!!!")
    if encontrado == False:
        print("No se han encontrado registro del auto")


# ---------------------------------------------------------------------------------------------------
# data test
def cargar_data_test():
    auto_1 = {
        "patente": "tcrt60",
        "marca": "hyunday",
        "modelo": "grandi10",
        "año": 2024,
        "usado": False,
        "precio": 9000000,
    }
    auto_2 = {
        "patente": "rgbc45",
        "marca": "volvo",
        "modelo": "x354",
        "año": 2021,
        "usado": False,
        "precio": 15000000,
    }
    auto_3 = {
        "patente": "dltt09",
        "marca": "chebrolet",
        "modelo": "saun25",
        "año": 2026,
        "usado": False,
        "precio": 30000000,
    }
    registro_autos_list.append(auto_1)
    registro_autos_list.append(auto_2)
    registro_autos_list.append(auto_3)
    print("\n <<< data test cargada >>>")


# -----------------------------------------------------------------------------------------------
# funciones de transaccion
def agregar_auto():
    # pedimos los datos
    patente = str(input("Ingrese su patente: ")).strip().upper()
    while not validar_patente(patente):
        patente = str(input("Ingrese su patente: ")).strip().upper()

    marca = str(input("Ingrese marca del auto: ")).strip()
    while not validar_texto_vacio(marca):
        marca = str(input("Ingrese marca del auto: ")).strip()

    modelo = str(input("Ingrese modelo del auto: ")).strip()
    while not validar_texto_vacio(modelo):
        modelo = str(input("Ingrese modelo del auto: ")).strip()

    while True:
        try:
            año = int(input("Ingrese año del auto: "))
            while not validar_año(año):
                año = int(input("Ingrese año del auto: "))
            break
        except:
            print("ERROR, dede ser un numero")

    es_usado = str(input("¿Es usado (S/N)?")).strip().upper()
    while not validar_usado(es_usado):
        es_usado = str(input("¿Es usado (S/N)?")).strip().upper()
    usado = True if es_usado == "S" else False

    while True:
        try:
            precio = int(input("Ingrese precio del auto: "))
            while not validar_precio(precio):
                precio = int(input("Ingrese precio del auto: "))
            break
        except:
            print("ERROR, debe ser un numero")
    # -----------------------------------------------------------------------------------------------
    # armamos el json
    registro_autos = {
        "patente": patente,
        "marca": marca,
        "modelo": modelo,
        "año": año,
        "usado": usado,
        "precio": precio,
    }
    # -----------------------------------------------------------------------------------------------
    # cargamos json a la base de datos
    registro_autos_list.append(registro_autos)
    print(".... registro almacenado!!!")

    print("la base de datos es")
    print(registro_autos_list)
