import csv
import matplotlib.pyplot as plt

def generar_graficas(archivo_csv):

    # Listas donde guardaremos los datos
    digitos = []
    tiempo_rec = []
    tiempo_kara = []
    tiempo_py = []
    pasos_rec = []
    pasos_kara = []

    # -----------------------------
    #        LECTURA CSV
    # -----------------------------
    with open(archivo_csv, "r") as file:
        reader = csv.DictReader(file)

        for fila in reader:
            digitos.append(int(fila["digitos"]))

            # Tiempo
            tiempo_rec.append(float(fila["tiempo_recursiva"]) if fila["tiempo_recursiva"] else None)
            tiempo_kara.append(float(fila["tiempo_karatsuba"]) if fila["tiempo_karatsuba"] else None)
            tiempo_py.append(float(fila["tiempo_python"]) if fila["tiempo_python"] else None)

            # Pasos
            pasos_rec.append(int(fila["pasos_recursiva"]) if fila["pasos_recursiva"] else None)
            pasos_kara.append(int(fila["pasos_karatsuba"]) if fila["pasos_karatsuba"] else None)

    # /////////////////////////////////////////////////////////
    #                      GRAFICA 1
    #         TIEMPO vs DIGITOS (ESCALA NORMAL)
    # /////////////////////////////////////////////////////////
    plt.figure(figsize=(10,6))
    plt.plot(digitos, tiempo_rec, label="Recursiva")
    plt.plot(digitos, tiempo_kara, label="Karatsuba")
    plt.plot(digitos, tiempo_py, label="Python")
    plt.xlabel("Dígitos")
    plt.ylabel("Tiempo (segundos)")
    plt.title("Tiempo vs Dígitos")
    plt.legend()
    plt.grid()
    plt.savefig("tiempo_vs_digitos.png", dpi=300)
    plt.close()

    # /////////////////////////////////////////////////////////
    #                      GRAFICA 2
    #         PASOS vs DIGITOS (ESCALA NORMAL)
    # /////////////////////////////////////////////////////////
    plt.figure(figsize=(10,6))
    plt.plot(digitos, pasos_rec, label="Recursiva")
    plt.plot(digitos, pasos_kara, label="Karatsuba")
    plt.xlabel("Dígitos")
    plt.ylabel("Pasos")
    plt.title("Pasos vs Dígitos")
    plt.legend()
    plt.grid()
    plt.savefig("pasos_vs_digitos.png", dpi=300)
    plt.close()

    # /////////////////////////////////////////////////////////
    #                      GRAFICA 3
    #         TIEMPO vs DIGITOS (ESCALA LOG)
    # /////////////////////////////////////////////////////////
    plt.figure(figsize=(10,6))
    plt.plot(digitos, tiempo_rec, label="Recursiva")
    plt.plot(digitos, tiempo_kara, label="Karatsuba")
    plt.plot(digitos, tiempo_py, label="Python")
    plt.xlabel("Dígitos")
    plt.ylabel("Tiempo (segundos)")
    plt.title("Tiempo vs Dígitos (Escala Log)")
    plt.yscale("log")
    plt.legend()
    plt.grid()
    plt.savefig("tiempo_vs_digitos_log.png", dpi=300)
    plt.close()

    # /////////////////////////////////////////////////////////
    #                      GRAFICA 4
    #         PASOS vs DIGITOS (ESCALA LOG)
    # /////////////////////////////////////////////////////////
    plt.figure(figsize=(10,6))
    plt.plot(digitos, pasos_rec, label="Recursiva")
    plt.plot(digitos, pasos_kara, label="Karatsuba")
    plt.xlabel("Dígitos")
    plt.ylabel("Pasos")
    plt.title("Pasos vs Dígitos (Escala Log)")
    plt.yscale("log")
    plt.legend()
    plt.grid()
    plt.savefig("pasos_vs_digitos_log.png", dpi=300)
    plt.close()

    print("Gráficas generadas exitosamente:")
    print("- tiempo_vs_digitos.png")
    print("- pasos_vs_digitos.png")
    print("- tiempo_vs_digitos_log.png")
    print("- pasos_vs_digitos_log.png")


# Ejecutar
if __name__ == "__main__":
    generar_graficas("resultados.csv")
