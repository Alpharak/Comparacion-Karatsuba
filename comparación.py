import time
import random
import csv

from algoritmos_mult import (
    multiplicacion_recursiva,
    multiplicacion_karatsuba
)

# Archivo donde se guardan los resultados
ARCHIVO_SALIDA = "resultados.csv"

# Configuración inicial
DIGITOS_INICIO = 1
DIGITOS_MAX = 20000


# Genera un número entero grande según la cantidad de dígitos
def generar_numero(digitos):
    return random.randint(10**(digitos - 1), 10**digitos - 1)


# Crea el archivo csv con los nombres de columnas
def preparar_csv():
    with open(ARCHIVO_SALIDA, "w", newline="") as archivo:
        escribir = csv.writer(archivo)
        escribir.writerow([
            "digitos",
            "a",
            "b",
            "tiempo_recursiva",
            "pasos_recursiva",
            "tiempo_karatsuba",
            "pasos_karatsuba",
            "tiempo_python"
        ])


# Guarda una fila de datos en el csv
def guardar_fila(*datos):
    with open(ARCHIVO_SALIDA, "a", newline="") as archivo:
        escribir = csv.writer(archivo)
        escribir.writerow(datos)
    print("Datos guardados para", datos[0], "digitos")


# Programa principal
def main():
    preparar_csv()

    print("Iniciando comparación…")
    print("Presiona Enter para continuar, 'stop' para terminar")

    digitos = DIGITOS_INICIO
    continuar = True

    while continuar and digitos <= DIGITOS_MAX:

        a = generar_numero(digitos)
        b = generar_numero(digitos)

        print("\nProbando", digitos, "digitos")

        # Recursiva
        try:
            resultado_r, pasos_r, tiempo_r = multiplicacion_recursiva(a, b)
            print("Recursiva:", tiempo_r, "segundos,", pasos_r, "pasos")
        except Exception:
            resultado_r = pasos_r = tiempo_r = None
            print("Recursiva: error")

        # Karatsuba
        try:
            resultado_k, pasos_k, tiempo_k = multiplicacion_karatsuba(a, b)
            print("Karatsuba:", tiempo_k, "segundos,", pasos_k, "pasos")
        except Exception:
            resultado_k = pasos_k = tiempo_k = None
            print("Karatsuba: error")

        # Python nativo
        try:
            inicio_py = time.time()
            resultado_py = a * b
            tiempo_py = time.time() - inicio_py
            print("Python:", tiempo_py, "segundos")
        except Exception:
            tiempo_py = None
            print("Python: error")

        # Verificación si ambos algoritmos dieron resultado
        if resultado_r is not None and resultado_k is not None:
            if resultado_r == resultado_k == resultado_py:
                print("Resultados consistentes")
            else:
                print("Resultados inconsistentes")

        # Guardar datos
        guardar_fila(
            digitos, a, b,
            tiempo_r, pasos_r,
            tiempo_k, pasos_k,
            tiempo_py
        )

        # Pregunta para continuar
        entrada = input("\nEnter para seguir, 'stop' para terminar: ").strip().lower()
        if entrada == "stop":
            continuar = False
            print("Ejecución detenida")
        else:
            digitos += 1
            print("Siguiente tamaño:", digitos)

    print("\nFinalizado. Último tamaño probado:", digitos - 1)
    print("Resultados en resultados.csv")


if __name__ == "__main__":
    main()
