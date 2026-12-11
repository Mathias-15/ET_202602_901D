def validar_texto(texto):
    return texto.strip() != ""


def validar_mayor_cero(valor):
    return valor > 0 


def validar_mayor_igual_cero(valor):
    return valor >=0


def validar_sn(valor):
    return valor == "s" or valor == "n"


def buscar_codigo (diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
        return False
    

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def copias_genero(albumes, catalogo, genero):
    total = 0
    for codigo in albumes:
        if albumes [codigo][2].lower() == genero.lower():
            if buscar_codigo(catalogo, codigo):
                total += catalogo[codigo][1]
                print(f"El total de copias disponibles es: {total}")


def busqueda_precio(albumes, catalogo, p_main, p_max):
    resultados = []
    for codigo in catalogo:
        precio = catalogo[codigo][0]
        copias = catalogo[codigo][1]
        if p_main <= precio <=p_max and copias > 0:
            if buscar_codigo(albumes, codigo):
                titulo = albumes[codigo][0]
                resultados.append(f"{titulo}--{codigo}")

    if len(resultados) == 0:
      print("Los álbumes en ese rango de precios.")
    else:
        resultados.sort()
        print("Los álbumes encontrados son:", resultados)


def actualizar_precios(catalogo, codigo, nuevo_precio):
    if buscar_codigo(catalogo, codigo):
        catalogo[codigo][0] = nuevo_precio
        return True
    return False


def agregar_album(albumes, catalogo, codigo, titulo, artista, genero, anio_lanzamiento, sello_discografico, es_nacional, precio, copias):
    if buscar_codigo(albumes, codigo) or buscar_codigo( catalogo, codigo):    
        return False
    
    albumes[codigo] = [titulo, artista, genero, anio_lanzamiento, sello_discografico, es_nacional]
    catalogo[codigo] = [precio, copias]
    return True


def eliminar_album(albumes, catalogo, codigo,):
    if buscar_codigo(albumes, codigo) and buscar_codigo(catalogo, codigo):
        del albumes[codigo]
        del catalogo[codigo]
        return True
    return False


def main():
    albumes = {
     'AL001' :['Tierra y Mar', 'Los porteños', 'rock', 2018, 'Sonidosur', True],
     'AL002' :['Noche Eterna', 'Dark room', 'metal', 2020, 'NightLabel', False],
     'AL003' :['POP Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
     'AL004' :['Alma Latina', 'C. Reyes' 'salsa', 2019, 'RitmoVivo', True],
     'AL005' :['Jazz en Casa', 'The Blue trio', 'jazz', 2021, 'BlueNote', False],
     'AL006' :['Electronica 5.0', 'DJ phantom', 'electronica', 2023, 'WaveSound', False],
}
    

catalogo = {
    'AL001': [9990, 8],
    'AL002': [11990, 0],
    'AL003': [7990, 15],
    'AL004': [9990, 4],
    'AL005': [13990, 2],
    'AL006': [8990, 7],
}    

while True:
    print(".\n========== MENÚ PRINCIPAL ===========")
    print("1. copias por género")
    print("2. Búsqueda de álbumes por rango de precio")
    print("3. Actualizar precio de álbum")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
    print("======================================")

    opcion = leer_opcion()

    if opcion == 1:
        genero = input("Ingrese género a consultar: "). strip()
        copias_genero(albumes ,catalogo, genero)

    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min < 0 or p_min > p_max:
                    print("El precio mínimo debe ser mayor o igual que  a cero y menor o igualal precio máximo")
                else:
                    break
            except ValueError:
                print("Debe ingresar valores enteros")
            
            busqueda_precio(albumes, catalogo, p_min, p_max)

    elif opcion == 6:
        print("Programa finalizado.")
        break        
                    

main()
  