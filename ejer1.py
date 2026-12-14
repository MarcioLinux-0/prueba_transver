albumes = []
s or S = True
n or N = False


def mostrar_menu():
    print("1. Copias por genero")
    print("2. Busqueda de albumes por rango de precio")
    print("3. Actualizar precio de album")
    print("4. Agregar album")
    print("5. Eliminar album")
    print("6. Salir")


def leer_opcion():
    try:
        opcion = int(input("Ingrese una opcion (1-6): "))
    except ValueError:
        print("Opcion no valida ingrese nuevamente.")

    if 1 <= opcion <= 6:
        return



def verificar_titulo(texto):
    return texto.split() != ""

def verificar_artista(texto):
    return texto.split() != ""

def verificar_genero(texto):
    return texto.split() != ""

def verificar_año(texto):
    try:
        return int(texto) > 0
    except ValueError:
        print("Ingrese un numero entero o mayor a 0")

def verificar_sello(texto):
    return texto.split != ""

def verificar_nacional(texto):
    if texto == "s" or texto == "n":
        return True or False


def verificar_precio(texto):
    try:
        return int(texto) > 0
    except ValueError:
        print("Ingrese un numero entero o mayor a 0")


def verificar_copias(texto):
    try:
        return int(texto) >= 0
    except ValueError:
        print("ingrese un numero entero mayor a 0")


def copias_genero(albumes,catalogo,genero):
    print(f"{albumes}")
    return

def busqueda_precio(diccionario,codigo):
    print(f"{diccionario}")

def buscar_codigo(diccionario,codigo):
    if codigo == True:
        return True
    elif codigo == False:
        return False

def actualizar_precio(catalogo, codigo, nuevo_precio):
    buscar_codigo()

    if buscar_codigo == True:
        print("Precio actualizado.")

    elif buscar_codigo == False:
        print("El codigo no existe")

    

def agregar_album(albumes):
    codigo = input("Ingrese el codigo: ")
    titulo = input("Ingrese el titulo: ")
    artista = input("Ingrese el artista: ")
    genero = input("Ingres el genero: ")
    sello_discografico = input("Ingrese el sello discografico")
    nacional = str(input("Ingrese si es nacional o no (S-N) "))
    try:
        año_lanzamiento = int(input("Ingrese el año de lanzamiento: "))
        precio = int(input("Ingrese el precio: "))
        copias = int(input("Ingrese el numero de copias: "))

    except ValueError:
        print("Ingrese un numero entero valido. ")

    albumes = {
        "codigo":codigo,
        "titulo":titulo,
        "artista":artista,
        "genero":genero,
        "sello_discografico":sello_discografico,
        "nacional":nacional,
        "año_lanzamiento":año_lanzamiento,
        "precio":precio,
        "copias":copias,
    }






def eliminar_album():
    for album in albumes:
        album.pop()
        print("Album eliminado con exito")









encendido = True
while encendido == True:
    mostrar_menu()
    leer_opcion()
    
    if leer_opcion == 1:

        verificar_genero = input("Ingrese el nombre de un genero musical: ")
        verificar_genero()
        copias_genero()


    if leer_opcion == 2:
        busqueda_precio()


    if leer_opcion == 3:
        codigo = int(input("Ingrese el codigo a ingresar o buscar"))
        actualizar_precio()

        if actualizar_precio == True:
            print("precio actualizado correctamente")
        else:
            print("El codigo no existe.")


    if leer_opcion == 4:
        agregar_album()

    if leer_opcion == 5:
        eliminar_album()

    if leer_opcion == 6:
        print("Gracias por usar el sistema nos vemos.")
       