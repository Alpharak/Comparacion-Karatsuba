import time
import math
import sys

# La mulitplicación recusiva supera el limite por defetcto de recursiones en python al tener sobre 3-4 digitos
# Se aumento este limite para tener mas datos para las tablas
limite_original = sys.getrecursionlimit()
nuevo_limite = limite_original * 100000
sys.setrecursionlimit(nuevo_limite)

def multiplicacion_basica(a, b):
    # Multiplicación básica con suma repetida
    pasos = 0
    inicio_cronometro = time.time()

    # Cambio de signo si a o b son negativos
    signo = 1
    if a < 0 or b < 0:
        signo *= -1
    if a < 0 and b < 0:
        signo *= 1

    # Valores absolutos
    a_abs = abs(a)
    b_abs = abs(b)

    suma = 0
    for n in range(b_abs):
        suma += a_abs
        pasos += 1

    tiempo_suma = time.time() - inicio_cronometro
    return suma * signo, pasos, tiempo_suma



def multiplicacion_recursiva(a, b, pasos_recursiva=0, recursivo_inicio=None):
    # Multiplicación de dos números usando recursividad

    # Iniciar temporizador en la primera llamada
    if recursivo_inicio is None:
        recursivo_inicio = time.time()

    pasos_recursiva += 1

    # Caso base
    if a == 0 or b == 0:
        tiempo_recursivo = time.time() - recursivo_inicio
        return 0, pasos_recursiva, tiempo_recursivo

    # Signo final
    signo = -1 if (a < 0) ^ (b < 0) else 1

    # Abs
    a_abs = abs(a)
    b_abs = abs(b)

    # Caso base cuando uno es 1
    if a_abs == 1:
        tiempo_recursivo = time.time() - recursivo_inicio
        return b_abs * signo, pasos_recursiva, tiempo_recursivo

    if b_abs == 1:
        tiempo_recursivo = time.time() - recursivo_inicio
        return a_abs * signo, pasos_recursiva, tiempo_recursivo

    # Recursión: a*b = a*(b-1) + a
    resultado, pasos_recursiva, tiempo_recursivo = multiplicacion_recursiva(
        a_abs,
        b_abs - 1,
        pasos_recursiva,
        recursivo_inicio
    )

    return (resultado + a_abs) * signo, pasos_recursiva, tiempo_recursivo



def multiplicacion_karatsuba(a, b, pasos_karatsuba=0, karatsuba_inicio=None):
    # Multiplicación usando algoritmo de Karatsuba

    # Iniciar temporizador solo en la primera llamada
    if karatsuba_inicio is None:
        karatsuba_inicio = time.time()

    pasos_karatsuba += 1

    # Caso base si alguno es 0
    if a == 0 or b == 0:
        tiempo_karatsuba = time.time() - karatsuba_inicio
        return 0, pasos_karatsuba, tiempo_karatsuba

    # Signo
    signo = -1 if (a < 0) ^ (b < 0) else 1

    a_abs = abs(a)
    b_abs = abs(b)

    # Caso base Karatsuba
    if a_abs < 10 or b_abs < 10:
        tiempo_karatsuba = time.time() - karatsuba_inicio
        return a_abs * b_abs * signo, pasos_karatsuba, tiempo_karatsuba

    # Número de dígitos máximo
    pasos_karatsuba += 1
    n = max(len(str(a_abs)), len(str(b_abs)))

    # Mitad
    pasos_karatsuba += 1
    m = n // 2

    # División de números
    high1 = a_abs // 10**m
    low1  = a_abs % 10**m
    high2 = b_abs // 10**m
    low2  = b_abs % 10**m
    pasos_karatsuba += 4

    # Recursiones
    z0, pasos_karatsuba, _ = multiplicacion_karatsuba(low1, low2, pasos_karatsuba, karatsuba_inicio)
    pasos_karatsuba += 1

    z1, pasos_karatsuba, _ = multiplicacion_karatsuba(low1 + high1, low2 + high2, pasos_karatsuba, karatsuba_inicio)
    pasos_karatsuba += 1

    z2, pasos_karatsuba, _ = multiplicacion_karatsuba(high1, high2, pasos_karatsuba, karatsuba_inicio)
    pasos_karatsuba += 1

    # Combinación
    resultado_abs = z2 * 10**(2*m) + (z1 - z2 - z0) * 10**m + z0
    resultado = resultado_abs * signo
    pasos_karatsuba += 1

    tiempo_karatsuba = time.time() - karatsuba_inicio
    return resultado, pasos_karatsuba, tiempo_karatsuba
