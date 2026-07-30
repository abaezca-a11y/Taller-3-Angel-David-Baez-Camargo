"""
Idea matemática
----------------
Se modela cada materia como un vértice y cada arista indica que dos
materias comparten estudiantes (no pueden coincidir en horario). Un
coloreo propio del grafo asigna un color (franja horaria) a cada
vértice de modo que vértices adyacentes nunca compartan color.

El algoritmo voraz recorre los vértices en algún orden y, para cada
uno, elige el primer color que ningún vecino ya procesado esté
usando. Esto siempre produce un coloreo válido, pero no garantiza el
número mínimo de colores (el número cromático real): el resultado
depende del orden en que se visitan los vértices, y un mal orden
puede usar más colores de los estrictamente necesarios. Aun así,
sigue siendo útil porque es rápido y siempre entrega una asignación
correcta.
"""

from typing import Dict, List


def colorear_voraz(grafo: Dict[str, List[str]]) -> Dict[str, int]:
    """Asigna colores (enteros desde 0) a cada vértice con un algoritmo voraz."""
    colores: Dict[str, int] = {}

    for nodo in grafo:
        colores_vecinos = {colores[vecino] for vecino in grafo[nodo] if vecino in colores}

        color = 0
        while color in colores_vecinos:
            color += 1

        colores[nodo] = color

    return colores


def es_coloreo_valido(grafo: Dict[str, List[str]], colores: Dict[str, int]) -> bool:
    """Verifica que ningún par de vértices adyacentes comparta color."""
    return all(
        colores[nodo] != colores[vecino]
        for nodo in grafo
        for vecino in grafo[nodo]
    )


def agrupar_por_color(colores: Dict[str, int]) -> Dict[int, List[str]]:
    """Reorganiza {vértice: color} en {color: [vértices]} para imprimir bonito."""
    grupos: Dict[int, List[str]] = {}
    for nodo, color in colores.items():
        grupos.setdefault(color, []).append(nodo)
    return grupos


# Grafo de conflictos: 10 materias, arista = comparten estudiantes.
MATERIAS_UNAL = {
    "Discretas":    ["Calculo", "ProgramacionI"],
    "Calculo":      ["Discretas", "Fisica", "Estadistica"],
    "ProgramacionI": ["Discretas", "BasesDeDatos", "Algoritmos"],
    "Fisica":       ["Calculo", "Ecuaciones"],
    "Estadistica":  ["Calculo", "BasesDeDatos"],
    "BasesDeDatos": ["ProgramacionI", "Estadistica"],
    "Algoritmos":   ["ProgramacionI", "Etica"],
    "Ecuaciones":   ["Fisica", "Redes"],
    "Redes":        ["Ecuaciones", "Etica", "Ingles"],
    "Etica":        ["Algoritmos", "Redes"],
    "Ingles":       ["Redes"],
}


if __name__ == "__main__":
    print("=== Punto 6: Coloreo de grafos (horarios de exámenes) ===\n")

    colores = colorear_voraz(MATERIAS_UNAL)
    valido = es_coloreo_valido(MATERIAS_UNAL, colores)
    print(f"¿Coloreo válido (sin choques)?: {'Sí' if valido else 'No'}")

    grupos = agrupar_por_color(colores)
    print(f"Franjas horarias usadas: {len(grupos)}\n")
    for color, materias in sorted(grupos.items()):
        print(f"Franja {color}: {', '.join(materias)}")
