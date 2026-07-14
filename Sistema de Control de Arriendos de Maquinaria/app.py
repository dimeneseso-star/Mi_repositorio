import modulo as me
import os
def main():
    #Diccionario maquinas: [NOMBRE, CATEGORIA(pesada/herramientas), COSTO_DIA, DISPONIBILIDAD]
    maquinas={
        "REQ01":["Exacavadora", "Pesada", 150000, True],
        "REQ02":["Rotomartillo", "Herramientas", 25000, True],
        "REQ03":["Grua Horquilla", "Pesada", 90000, False],
        "REQ04":["Betonera", "Herramientas", 35000, True]
    }
    #Diccionario arriendos: [Dias_arrendada, Total_acumulado]
    arriendos={
        "REQ01":[5, 750000],
        "REQ02":[2, 50000],
        "REQ03":[10, 900000],
        "REQ04":[0, 0]
    }
    while True:
        os.system("cls")
        print("""
    ============== ARRIENDOS CONSTRU-RENT =================
    1. Ganancia total por categoría
    2. Buscar máquinas por rango de tarifa diaria
    3. Actualizar tarifa de una máquina
    4. Registrar nueva máquina
    5. Eliminar máquina del catálogo
    6. Mostrar catálogo completo
    7. Salir
    ========================================================""")
        opcion=me.leer_opcion()
        match (opcion):
            case 1:
                os.system("cls")
                print("Ganancia total por categoria") #pedimos la categoria al usuario
                categoria=input("Ingrese la categoria: ").strip()
                encontrado, total =me.ganancia_por_categoria(categoria, maquinas, arriendos) #llamamos a la funcion pasando los argumentos y guardamos las respuestas
                if encontrado == True: #evaluamos la respuesta para msotrar el print correspondiente
                    print(f"La ganancia total para la categoria {categoria} es: {total}")
                else:
                    print(f"[ERROR]: No se a encontrado maquinas registradas en la categoria {categoria}")
                os.system("pause")
            case 2:
                os.system("cls")
                print("Buscar maquinas por rango de tarifa diaria")
                try:
                    minima=int(input("Ingrese tarifa minima: "))#Pedimos los rangos de precios al usuario (estos activaran el ValueError, si ponen str)
                    maxima=int(input("Ingrese tarifa maxima: "))
                    lista_resultado = me.buscar_por_tarifa(minima, maxima, maquinas)#llamamos a la funcion pasandole las variables creadas
                    if len(lista_resultado) > 0: #evaluamos si la lista contiene elementos
                        print("Maquinas disponibles encontradas")
                        for maquina in lista_resultado: # Recorremos la lista para imprimir cadaBetonera / Excavadora encontrada
                            print(maquina)
                    else:
                        print("[INFO]: No se han encontrado maquinas disponibles en ese rango de tarifas")
                except ValueError:# Este escudo atrapa el error si el usuario no ingresa números enteros
                    print("[ERROR]: Las tarifas ingresadas deben ser numeros enteros validos")
                os.system("pause")
            case 3:
                os.system("cls")
                print("Actualizar tarifa de una maquina")
                codigo=(input("Ingrese el ID de la maquina (ej: REQ01): ")).upper().strip()
                if me.buscar_maquina(codigo, maquinas): # 1. Primero usamos la función de búsqueda para validar si existe
                    try:
                        nueva_tarifa= int(input("Ingrese la nueva tarifa diaria de la maquina: "))# 2. Si existe, le pedimos de forma segura la nueva tarifa
                        me.actualizar_tarifa(codigo, nueva_tarifa, maquinas) # 3. Llamamos a la función que acabamos de crear para que cambie el valor
                        print(f"Tarifa de la maquina {codigo} actualizada correctamente")
                    except ValueError:
                        print("[ERROR]: La tarifa debe ser un numero entero valido")
                else:# Si la función de búsqueda devolvió False, mostramos el error exigido por la pauta
                    print(f"[ERROR]: El ID {codigo} no existe en el catalogo")
                os.system("pause")
            case 4:
                os.system("cls")
                print("Registrar nueva máquina")
                codigo=(input("Ingrese el ID de la maquina (ej: REQ01): ")).upper().strip()
                # 1. REUTILIZAMOS tu función de búsqueda para ver si ya existe
                if me.buscar_maquina(codigo, maquinas):
                    print(f"[ERROR]: El ID {codigo} ya esta registrado en el sistema")
                else:
                    # 2. Si NO existe, procedemos a pedir los datos con escudo protector
                    try:
                        nombre = input("Ingrese el nombre de la máquina: ").strip()
                        categoria = input("Ingrese categoría (Pesada/Herramientas): ").strip()
                        costo = int(input("Ingrese el costo por día: "))
                        # 3. Llamamos a la función del módulo pasándole todo lo solicitado
                        me.registrar_maquina(codigo, nombre, categoria, costo, maquinas, arriendos)
                        print(f"Máquina {codigo} agregada al catálogo correctamente.")
                    except ValueError:
                        print("[ERROR]: El costo por día debe ser un número entero válido")
                os.system("pause")
            case 5:
                os.system("cls")
                print("Eliminar máquina del catálogo")
                codigo=(input("Ingrese el ID de la maquina (ej: REQ01): ")).upper().strip()
                # 1. REUTILIZAMOS tu función de búsqueda para ver si ya existe
                if me.buscar_maquina(codigo, maquinas):
                    me.eliminar_maquina(codigo, maquinas, arriendos)
                    print(f"Se a eliminado la maquina {codigo} exitosamente")
                else:
                    print(f"[ERROR]: El ID {codigo} no existe")
                os.system("pause")
            case 6:
                os.system("cls")
                print("Mostrar catálogo completo")
                # Listamos directamente todas las máquinas sin preguntar ID
                for codigo_maq, datos in maquinas.items():
                    print(f"ID: {codigo_maq} | Nombre: {datos[0]} | Categoría: {datos[1]} | Tarifa: ${datos[2]} | Disponible: {datos[3]}")
                os.system("pause")
            case 7:
                os.system("cls")
                print("cerrando aplicacion ....")
                break
            case _:
                os.system("cls")
                print("[ERROR]: Opcion seleccionada no valida")
                os.system("pause")

# CRUCIAL: Esta línea inicia todo el programa cuando ejecutas app.py
if __name__ == "__main__":
    main()