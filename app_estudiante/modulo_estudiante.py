import os

# Un modulo/libreria es un archivo que contendra la lista (BD) y ademas funciones
# de validacion y de transaccion (agregar, listar, etc)
estudiante_list = []  # base de datos vacia (lista)


# ----------------- Funciones validadoras----------------------
# def, se usa para validar funciones (en base a True y False)


# Cuando una funcion ejecuta un return, es hasta ese punto la ejecucion de la funcion,
# lo que proboca que se detenga la funcion
def validar_run(run):
    if len(run.strip()) > 0:
        return True  # valida
    else:
        print("ERROR: no puede estar vacio")
        return False  # no validado


# ----------------------------------------------------------------------------------------------------
#  validadores propuestos (hacer en casa)
# REGLA: El nombre del estudiante y la carrera
# SOLO pueden ser letra NO numeros
def validar_solo_texto(texto):
    if (
        texto.isalpha()
    ):  # isalpha es un comando que arroja TRUE si todos los caracteres son texto
        return True  # Esta valido
    else:
        print("ERROR: solo deben sewr letras")
        return False  # NO VALIDADO


# ----------------------------------------------------------------------------------------------------
# REGLA: La jornada es D o V (diurno o vespertino)
def validar_jornada(jornada):
    if jornada in ["D", "V"]:
        return True  # Esta valido
    else:
        print("ERROR: es valido solo D o V")
        return False  # NO VALIDADO


# estas reglas debemos agregarla en la funcion de registrar para validar datos
# (nombre / carrera / jornada)


# ----------------------------------------------------------------------------------------------------
def buscar_estudiante(run):
    for estudiante in estudiante_list:
        if estudiante["run"] == run.strip():
            return estudiante  # lo encontro

    print("NO hay registros con dicho run")
    return None  # no hay retorno, ya que no lo encontro (None = no encontrado)


# --------------------------------------------------------------------------------------------------
def buscar_estudiante_run():
    run = str(input("Ingrese run. ")).strip().upper()
    while not validar_run(run):
        run = str(input("Ingrese nombre: ")).strip().upper()

    if buscar_estudiante(run) == None:
        print("El estudiante no existe")
    else:
        estudiante = buscar_estudiante(run)
        print(f"""
                -----------------------------------------
                Run: {estudiante["run"]}
                Nombre: {estudiante["nombre"]}
                Carrera: {estudiante["carrera"]}
                Jornada: {estudiante["jornada"]} """)


# ------------------ Funciones transacciones-------------------------
def registrar_estudiante():
    # solicitamos todos los datos y validamos
    run = str(input("Ingrese run. ")).strip().upper()
    while not validar_run(run):
        run = str(input("Ingrese nombre: ")).strip().upper()

    nombre = str(input("Ingrese nombre: ")).strip()
    while not validar_solo_texto(nombre):
        nombre = str(input("Ingrese nombre: ")).strip()

    carrera = str(input("Ingrese carrera: ")).strip()
    while not validar_solo_texto(nombre):
        nombre = str(input("Ingrese nombre: ")).strip()

    jornada = str(input("Ingrese jornada: ")).strip().upper()
    while not validar_jornada(jornada):
        jornada = str(input("Ingrese jornada: ")).strip().upper()

    # con los datos validados armamos el json
    estudiante = {"run": run, "nombre": nombre, "carrera": carrera, "jornada": jornada}
    # el json lo llevamos a la lista de base de datos
    estudiante_list.append(estudiante)
    print(".... registro alamacenado!!")


# ----------------------------------------------------------------------------------------------------
def listar_estudiantes():
    # primero pregutamos si hay datos
    if len(estudiante_list) == 0:
        print("NO hay registros en la base de datos")
    else:
        for estudiante in estudiante_list:
            print(f"""
                -----------------------------------------
                Run: {estudiante["run"]}
                Nombre: {estudiante["nombre"]}
                Carrera: {estudiante["carrera"]}
                Jornada: {estudiante["jornada"]} """)


# ----------------------------------------------------------------------------------------------------
def eliminar_estudiante():
    # solicitamos el run del usuario
    run = str(input("Ingrese run. ")).strip().upper()
    while not validar_run(run):
        run = str(input("Ingrese nombre: ")).strip().upper()

    # si existe registro con dicho run debes enviar un mensaje al usuario
    if buscar_estudiante(run) == None:
        print("NO hay registro con dicho RUN")
    else:
        for estudiante in estudiante_list:
            if estudiante["run"] == run:
                estudiante_list.remove(estudiante)
                print("REGISTRO ELIMINADO")


# ------------------------------------------------------------------------------------------------
def cargar_data_test():
    # vamos a crear 3 json estudiantes
    estudiante_1 = {
        "run": "111-1",
        "nombre": "Carol",
        "carrera": "analista",
        "jornada": "V",
    }
    estudiante_2 = {
        "run": "222-2",
        "nombre": "Pablo",
        "carrera": "redes",
        "jornada": "D",
    }
    estudiante_3 = {
        "run": "333-3",
        "nombre": "Pedro",
        "carrera": "redes",
        "jornada": "V",
    }
    # --------------------------------------------------------------------------------------------------
    # ahora los cargas a la base de datos
    estudiante_list.append(estudiante_1)
    estudiante_list.append(estudiante_2)
    estudiante_list.append(estudiante_3)


# ---------------------------------------------------------------------------------------------------
