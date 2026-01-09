import os


def addRowToCSV(tupla, rutaFichero):
    info = ""
    for i in range(len(tupla) - 1):
        info += f"{tupla[i]},"
    info += f"{tupla[-1]}\n"
    with open(rutaFichero, "a") as f:
        f.write(info)

rutaFichero = "etapas-camino.csv"

if(os.path.exists("etapas-camino.csv")):
    print("Existe")
else:
    open("etapas-camino.csv", "x")

addRowToCSV(["Prueba", 2, 1.3, "xd"], rutaFichero)