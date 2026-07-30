"""
Idea matemática
----------------
Un mintérmino es una mezcñla específica de las variables de
entrada (todas presentes, negadas o sin negar) para la cual la
función vale 1. Por ejemplo, con variables A, B, C, el mintérmino 5
(binario 101) representa la fila A=1, B=0, C=1.

Dos expresiones son equivalentes si dan exactamente la misma
tabla de verdad, es decir, si valen 1 exactamente para el mismo
conjunto de mintérminos. La simplificación busca una expresión más
simple (menos compuertas) que sea igual a la original.

Quine-McCluskey combina mintérminos que difieren en un solo bit: si
"101" y "111" ambos valen 1, entonces la variable que cambia (el bit
del medio) es irrelevante para que la función sea 1 en ese subcaso,
y se puede escribir como "1-1" (donde "-" significa "no importa esta
variable"). Repitiendo esta combinación se obtienen los implicantes
primos; luego se seleccionan los esenciales (y algunos adicionales si
hace falta) hasta cubrir todos los mintérminos originales
"""

import itertools
from typing import Dict, FrozenSet, List, Set, Tuple

Termino = str  # ej. "1-1" (0/1/-)


def _difiere_en_un_bit(t1: Termino, t2: Termino):
    """Si t1 y t2 difieren en exactamente una posición no-dash, devuelve esa posición."""
    posiciones_distintas = [i for i in range(len(t1)) if t1[i] != t2[i]]
    if len(posiciones_distintas) == 1:
        i = posiciones_distintas[0]
        if t1[i] != "-" and t2[i] != "-":
            return i
    return None


def obtener_implicantes_primos(minterminos: List[int], n_vars: int) -> Set[Tuple[Termino, FrozenSet[int]]]:
    """Combina mintérminos iterativamente hasta que ya no se puedan agrupar más."""
    terminos = [
        (format(m, f"0{n_vars}b"), frozenset([m])) for m in minterminos
    ]

    primos: Set[Tuple[Termino, FrozenSet[int]]] = set()

    while terminos:
        usados = set()
        combinados: Dict[Termino, FrozenSet[int]] = {}

        for i, j in itertools.combinations(range(len(terminos)), 2):
            t1, cubre1 = terminos[i]
            t2, cubre2 = terminos[j]
            pos = _difiere_en_un_bit(t1, t2)
            if pos is not None:
                nuevo = t1[:pos] + "-" + t1[pos + 1:]
                combinados[nuevo] = combinados.get(nuevo, frozenset()) | cubre1 | cubre2
                usados.add(i)
                usados.add(j)

        for idx, (t, cubre) in enumerate(terminos):
            if idx not in usados:
                primos.add((t, cubre))

        terminos = list(combinados.items())
        if not combinados:
            break

    return primos


def seleccionar_esenciales(
    primos: Set[Tuple[Termino, FrozenSet[int]]], minterminos: List[int]
) -> Set[Termino]:
    """Elige implicantes primos esenciales y, si falta cobertura, los rellena de forma voraz."""
    cobertura: Dict[int, List[Termino]] = {m: [] for m in minterminos}
    for termino, cubre in primos:
        for m in cubre:
            if m in cobertura:
                cobertura[m].append(termino)

    primos_por_termino = {t: c for t, c in primos}
    seleccionados: Set[Termino] = set()

    #mintérminos cubiertos por un único implicante primo.
    for m, lista in cobertura.items():
        if len(lista) == 1:
            seleccionados.add(lista[0])

    cubiertos: Set[int] = set()
    for t in seleccionados:
        cubiertos |= primos_por_termino[t]

    # Cobertura para los mintérminos que aún faltan.
    pendientes = set(minterminos) - cubiertos
    while pendientes:
        mejor_termino = max(primos_por_termino, key=lambda t: len(primos_por_termino[t] & pendientes))
        seleccionados.add(mejor_termino)
        pendientes -= primos_por_termino[mejor_termino]

    return seleccionados


def termino_a_texto(termino: Termino, nombres_variables: List[str]) -> str:
    """Convierte un patrón como '--1' en una expresión como 'C'."""
    partes = []
    for bit, variable in zip(termino, nombres_variables):
        if bit == "1":
            partes.append(variable)
        elif bit == "0":
            partes.append(f"¬{variable}")
    return " ∧ ".join(partes) if partes else "1"


def simplificar(minterminos: List[int], n_vars: int, nombres_variables: List[str]) -> str:
    """Punto de entrada: recibe mintérminos y devuelve la expresión SOP simplificada."""
    primos = obtener_implicantes_primos(minterminos, n_vars)
    esenciales = seleccionar_esenciales(primos, minterminos)
    return " ∨ ".join(termino_a_texto(t, nombres_variables) for t in sorted(esenciales))


def _evaluar_termino(termino: Termino, asignacion: Tuple[bool, ...]) -> bool:
    for bit, valor in zip(termino, asignacion):
        if bit == "1" and not valor:
            return False
        if bit == "0" and valor:
            return False
    return True


def verificar_equivalencia(minterminos: List[int], n_vars: int, terminos_simplificados: Set[Termino]) -> bool:
    """Compara, para las 2^n_vars combinaciones, la función original contra la simplificada."""
    for i in range(2 ** n_vars):
        asignacion = tuple(c == "1" for c in format(i, f"0{n_vars}b"))
        original = i in minterminos
        simplificada = any(_evaluar_termino(t, asignacion) for t in terminos_simplificados)
        if original != simplificada:
            return False
    return True


if __name__ == "__main__":
    print("=== Punto 8: Simplificación booleana ===\n")

    variables = ["A", "B", "C"]
    minterminos = [1, 3, 5, 7]

    primos = obtener_implicantes_primos(minterminos, n_vars=3)
    esenciales = seleccionar_esenciales(primos, minterminos)
    expresion_simplificada = simplificar(minterminos, n_vars=3, nombres_variables=variables)
    equivalente = verificar_equivalencia(minterminos, 3, esenciales)

    print(f"Mintérminos de entrada: {minterminos}")
    print(f"Expresión simplificada: {expresion_simplificada}")
    print(f"¿Misma tabla de verdad que la función original?: {'Sí' if equivalente else 'No'}")

    print("\n--- Segundo ejemplo, 4 variables ---")
    variables_4 = ["A", "B", "C", "D"]
    minterminos_4 = [0, 1, 2, 3, 8, 9, 10, 11]  # A=0 o (A=1,B=0): no depende de C ni D
    primos_4 = obtener_implicantes_primos(minterminos_4, n_vars=4)
    esenciales_4 = seleccionar_esenciales(primos_4, minterminos_4)
    expresion_4 = simplificar(minterminos_4, n_vars=4, nombres_variables=variables_4)
    equivalente_4 = verificar_equivalencia(minterminos_4, 4, esenciales_4)

    print(f"Mintérminos de entrada: {minterminos_4}")
    print(f"Expresión simplificada: {expresion_4}")
    print(f"¿Misma tabla de verdad que la función original?: {'Sí' if equivalente_4 else 'No'}")
