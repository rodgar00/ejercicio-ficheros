import os


def addRowToCSV(tupla, rutaFichero):
    info = ""
    for i in range(len(tupla) - 1):
        info += f"{tupla[i]},"
    info += f"{tupla[-1]}\n"
    with open(rutaFichero, "a") as f:
        f.write(info)


rutaFichero = "series.csv"

if os.path.exists(rutaFichero):
    print("Archivo ya existe")
else:
    open(rutaFichero, "x").close()
    addRowToCSV(("Serie", "Calificacion", "Vista"), rutaFichero)

menu = True

while menu:
    print("\nMenú\n1. Añadir serie\n2. Buscar serie\n3. Salir")

    opcion = input("Elige una opción 1-3:\n>> ")

    if opcion == "1":
        user = input("Dime una serie (Serie,Calificación,Vista): ")
        datos = tuple(user.split(","))
        if len(datos) == 3:
            addRowToCSV(datos, rutaFichero)
            print("Serie agregada correctamente")
        else:
            print("Ingresa 3 valores separados por comas")

    elif opcion == "2":
        buscar = input("Dime la serie que quieres ver:\n>> ").lower()
        encontrada = False
        fila_encontrada = None

        with open(rutaFichero, "r") as f:
            for linea in f:
                linea = linea.strip()
                fila = tuple(linea.split(","))
                if fila[0].lower() == buscar:
                    encontrada = True
                    fila_encontrada = fila
        if encontrada:
            print("Serie encontrada:", fila_encontrada)
        else:
            print("Serie no encontrada")

    elif opcion == "3":
        print("Has salido")
        menu = False

    else:
        print("No válido")
