biblioteca_list = []


# validaciones
def validar_texto_vacio(texto):
    try:
        if len(texto.strip()) > 0:
            return True
        else:
            print("ERROR, el texto no puede ir vacío")
            return False
    except AttributeError:
        print("ERROR, el valor ingresado no es texto válido")
        return False


def validacion_año(año):
    try:
        año = int(año)
        if año < 1500:
            print("ERROR, debe ser mayor o igual al año 1500")
            return False
        elif año > 2026:
            print("ERROR, debe ser menor o igual al año 2026")
            return False
        else:
            return True
    except ValueError:
        print("ERROR, el año no puede estar vacío y debe ser un valor numérico")
        return False


def validar_numero_paginas(paginas):
    try:
        paginas = int(paginas)
        if paginas > 0:
            return True
        else:
            print("ERROR, el libro no puede estar sin páginas")
            return False
    except ValueError:
        print("ERROR, el número de páginas debe ser un valor numérico")
        return False


def validar_codigo(codigo):
    if codigo is None:
        print("ERROR, el código no puede ser None")
        return False
    codigo = codigo.strip()
    if len(codigo) == 5 and codigo.isalnum():
        return True
    else:
        print("ERROR, el código debe tener exactamente 5 caracteres alfanuméricos")
        return False

def validacion_libro_digital(es_digital):
    if es_digital.strip().lower() == "si":
        return True
    elif es_digital.strip().lower() == "no":
        return False
    else:
        print("ERROR, debe ingresar 'si' o 'no'")
        return None

# transacciones
def agregar_libro():
    codigo = str(input("Ingrese codigo: ")).strip()
    while not validar_codigo(codigo):
        codigo = str(input("Ingrese codigo: ")).strip()

    titulo = str(input("Ingrese titulo: ")).strip()
    while not validar_texto_vacio(titulo):
        titulo = str(input("Ingrese titulo: ")).strip()

    autor = str(input("Ingrese nombre del autor: ")).strip()
    while not validar_texto_vacio(autor):
        autor = str(input("Ingrese nombre del autor: ")).strip()

    año = int(input("Ingrese año del libro: "))
    while not validacion_año(año):
        año = int(input("Ingrese año del libro: "))
    
    paginas=int(input("Ingrese cantidad de paginas del libro: "))
    while not validar_numero_paginas(paginas):   
        
        paginas=int(input("Ingrese cantidad de paginas del libro: "))
    
    es_digital = input("¿El libro es digital? (si/no): ").strip()
    while validacion_libro_digital(es_digital) is None:
        es_digital = input("¿El libro es digital? (si/no): ").strip()
    es_digital = validacion_libro_digital(es_digital)
    
# armamos el json
    libro = {
        "codigo" : codigo,
        "titulo" : titulo,
        "autor"  : autor,
        "año"    : año,
        "paginas": paginas,
        "digital": es_digital,
    }
# cargamos el json
    biblioteca_list.append(libro)
    print(" <<< registro almacenado >>> ")

#transaccion para listar libros
def mostrar_lista():
    if len(biblioteca_list) == 0:
        print("NO hay datos en la BD")
    else:
        for libro in biblioteca_list:
            print(f"""
                Codigo:  {libro["codigo"]}
                Titulo:  {libro["titulo"]}
                Autor:   {libro["autor"]}
                Año:     {libro["año"]}
                Paginas: {libro["paginas"]}
                Digitalizado: {libro["digital"]}""")

#transaccion para buscar libro
def buscar_libro_por_autor():
    autor = str(input("Ingrese nombre del autor: ")).strip()
    while not validar_texto_vacio(autor):
        autor = str(input("Ingrese nombre del autor: ")).strip()
    
    encontrado=False
    for libro in (biblioteca_list):
        if libro["autor"]==autor:
            encontrado=True
            print(f"""
                Codigo:  {libro["codigo"]}
                Titulo:  {libro["titulo"]}
                Autor:   {libro["autor"]}
                Año:     {libro["año"]}
                Paginas: {libro["paginas"]}
                Digitalizado: {libro["digital"]}""")
    if not encontrado:
        print("No se a encontrado el libro de dicho autor")
#transaccion para buscar libros por rango de paginas
def buscar_por_rango_de_paginas():
    # ✅ sin int() antes de validar
    rango_min = input("Ingrese cantidad mínima de páginas: ").strip()
    while not validar_numero_paginas(rango_min):
        rango_min = input("Ingrese cantidad mínima de páginas: ").strip()
    rango_min = int(rango_min)

    rango_max = input("Ingrese cantidad máxima de páginas: ").strip()
    while not validar_numero_paginas(rango_max):
        rango_max = input("Ingrese cantidad máxima de páginas: ").strip()
    rango_max = int(rango_max)

    # ✅ valida que min sea menor que max
    while rango_min > rango_max:
        print("ERROR, el mínimo no puede ser mayor que el máximo")
        rango_min = input("Ingrese cantidad mínima de páginas: ").strip()
        while not validar_numero_paginas(rango_min):
            rango_min = input("Ingrese cantidad mínima de páginas: ").strip()
        rango_min = int(rango_min)

    encontrado = False
    for libro in biblioteca_list:
        if rango_min <= libro["paginas"] <= rango_max:  # ✅ rango correcto
            encontrado = True
            print(f"""
                Código      : {libro['codigo']}
                Título      : {libro['titulo']}
                Autor       : {libro['autor']}
                Año         : {libro['año']}
                Páginas     : {libro['paginas']}
                Digitalizado: {libro["digital"]}""")
    #este evita error con el "encontrado"
    if not encontrado:
        print("No se encontraron libros en ese rango de páginas")
#transaccion para eliminar libros
def eliminar_libro():
    codigo = str(input("Ingrese codigo: ")).strip()
    while not validar_codigo(codigo):
        codigo = str(input("Ingrese codigo: ")).strip()
        
    encontrado=False
    for libro in biblioteca_list:
        if codigo in libro["codigo"]:
            encontrado=True
            biblioteca_list.remove(libro)
            print(" <<< Registro de libro eliminado >>>")
    if not encontrado:
        print("No se a encontrado el codigo del registro del libro")
# data test
def cargar_data_test():
    libro_1 = {
        "codigo"  : "AB123",
        "titulo"  : "El Principito",
        "autor"   : "Antoine de Saint",
        "año"     : 1943,
        "paginas" : 96,
        "digital" : False,
    }
    libro_2 = {
        "codigo"  : "XY999",
        "titulo"  : "Cien Años de Soledad",
        "autor"   : "Gabriel Garcia",
        "año"     : 1967,
        "paginas" : 432,
        "digital" : True,
    }
    libro_3 = {
        "codigo"  : "CD456",
        "titulo"  : "1984",
        "autor"   : "George Orwell",
        "año"     : 1949,
        "paginas" : 328,
        "digital" : True,
    }
    biblioteca_list.append(libro_1)
    biblioteca_list.append(libro_2)
    biblioteca_list.append(libro_3)
    print("\n\n <<< data test cargada >>>")