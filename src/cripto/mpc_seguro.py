"""
Idea matemática

Para ocultar un valor secreto x se usa un esquema de "compartir
secretos" aditivo módulo M: se generan k-1 números al azar y el
último se ajusta para que la suma de todos dé exactamente x módulo M.

Ejemplo con 3 partes y M grande:

    s1, s2  al azar en [0, M)
    s3 = (x - s1 - s2) mod M

de modo que:

    (s1 + s2 + s3) mod M = x

Cada servidor recibe una parte (s1, s2 o s3) de cada nota y no
tiene manera de volver a armar x viendo solo su propia parte, porque
cualquier valor de x es igual de probable dado un solo si (las otras
dos partes son uniformemente aleatorias). Solo cuando se juntan las
tres sumas parciales de todos los servidores se puede reconstruir la
suma total real, sin que nadie haya visto una nota individual.
"""

import random
from typing import Dict, List, Tuple

MODULO_POR_DEFECTO = 1_000_003
NOTA_MINIMA, NOTA_MAXIMA = 0, 50


def repartir_secreto(valor: int, modulo: int, num_partes: int = 3) -> Tuple[int, ...]:
    """Divide `valor` en `num_partes` números aleatorios módulo `modulo`.

    Las primeras (num_partes - 1) partes son aleatorias; la última se
    calcula para que la suma de todas dé `valor` módulo `modulo`.
    """
    partes = [random.randint(0, modulo - 1) for _ in range(num_partes - 1)]
    ultima_parte = (valor - sum(partes)) % modulo
    partes.append(ultima_parte)
    return tuple(partes)


def calcular_promedio_seguro(notas: List[int], modulo: int = MODULO_POR_DEFECTO) -> Dict:
    """Simula 3 servidores que suman notas sin ver ninguna en claro.

    Cada nota se reparte en 3 partes; cada servidor solo acumula la
    parte que le corresponde. Al final se suman los 3 acumulados para
    revelar la suma total (y de ahí el promedio), pero en ningún
    momento un servidor individual tuvo la lista de notas original.
    """
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")

    for nota in notas:
        if not (NOTA_MINIMA <= nota <= NOTA_MAXIMA):
            raise ValueError(f"La nota {nota} debe estar entre {NOTA_MINIMA} y {NOTA_MAXIMA}")

    acumulado = [0, 0, 0]
    for nota in notas:
        partes = repartir_secreto(nota, modulo, num_partes=3)
        for servidor in range(3):
            acumulado[servidor] = (acumulado[servidor] + partes[servidor]) % modulo

    suma_total = sum(acumulado) % modulo
    promedio = suma_total / len(notas)

    return {
        "acumulado_servidor_1": acumulado[0],
        "acumulado_servidor_2": acumulado[1],
        "acumulado_servidor_3": acumulado[2],
        "suma_total": suma_total,
        "promedio": promedio,
    }


if __name__ == "__main__":
    print("=== Punto 3: MPC básico ===\n")

    notas = [40, 35, 50, 25]
    resultado = calcular_promedio_seguro(notas)

    print(f"Notas originales: {notas}")
    print(f"Acumulado oculto servidor 1: {resultado['acumulado_servidor_1']}")
    print(f"Acumulado oculto servidor 2: {resultado['acumulado_servidor_2']}")
    print(f"Acumulado oculto servidor 3: {resultado['acumulado_servidor_3']}")
    print(f"Suma reconstruida: {resultado['suma_total']}")
    print(f"Promedio calculado: {resultado['promedio']}")

    print("\n--- Ejemplo de reparto de una sola nota ---")
    x = 37
    s1, s2, s3 = repartir_secreto(x, MODULO_POR_DEFECTO)
    print(f"Nota real x={x}; partes generadas: s1={s1}, s2={s2}, s3={s3}")
    print(f"(s1 + s2 + s3) mod M = {(s1 + s2 + s3) % MODULO_POR_DEFECTO} (debe dar {x})")
