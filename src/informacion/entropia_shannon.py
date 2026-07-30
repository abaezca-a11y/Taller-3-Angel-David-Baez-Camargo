"""
Idea matemática
----------------
Claude Shannon definió la entropía de una fuente de símbolos como:

    H = - sum( p_i * log2(p_i) )   para cada símbolo i

donde p_i es la probabilidad de aparición del símbolo i. La entropía
no mide la longitud del mensaje, sino su incertidumbre promedio: si
un símbolo aparece con probabilidad 1 (mensaje totalmente repetitivo,
como "AAAAAA"), no hay ninguna sorpresa al leer cada carácter y H = 0,
sin importar qué tan largo sea el texto. En cambio, si los símbolos
están distribuidos de forma pareja (mensaje variado, como un texto en
español normal), cada carácter aporta más "sorpresa" y H crece,
acercándose a log2(número de símbolos distintos) cuando la
distribución es uniforme.

En otras palabras: dos mensajes pueden tener el mismo número de
caracteres y entropías completamente distintas, porque lo que se mide
es qué tan predecible es el siguiente símbolo, no cuánto texto hay.
"""

import math
from collections import Counter
from typing import Dict


def frecuencias(texto: str) -> Dict[str, int]:
    """Cuenta cuántas veces aparece cada carácter en el texto."""
    return dict(Counter(texto))


def probabilidades(texto: str) -> Dict[str, float]:
    """Convierte las frecuencias en probabilidades (frecuencia / total)."""
    conteo = frecuencias(texto)
    total = len(texto)
    if total == 0:
        return {}
    return {simbolo: veces / total for simbolo, veces in conteo.items()}


def entropia(texto: str) -> float:
    """Calcula H = -sum(p_i * log2(p_i)) sobre los símbolos del texto."""
    probs = probabilidades(texto)
    if not probs:
        return 0.0
    resultado = -sum(p * math.log2(p) for p in probs.values())
    return resultado + 0.0  # evita el -0.0 de coma flotante cuando H es exactamente 0


def comparar_entropias(texto1: str, texto2: str) -> Dict:
    """Compara la entropía de dos textos e indica cuál es más incierto."""
    h1, h2 = entropia(texto1), entropia(texto2)
    if h1 > h2:
        conclusion = "El primer texto tiene mayor entropía (es más impredecible)"
    elif h2 > h1:
        conclusion = "El segundo texto tiene mayor entropía (es más impredecible)"
    else:
        conclusion = "Ambos textos tienen la misma entropía"
    return {"entropia_texto1": h1, "entropia_texto2": h2, "conclusion": conclusion}


if __name__ == "__main__":
    print("=== Punto 9: Entropía de Shannon ===\n")

    repetitivo = "AAAAAAAAAAAAAAAAAAAA"
    variado = "el veloz murcielago hindu comia feliz cardillo y kiwi"

    for nombre, texto in [("Mensaje repetitivo", repetitivo), ("Mensaje variado", variado)]:
        print(f"--- {nombre}: \"{texto}\" ---")
        print(f"Frecuencias: {frecuencias(texto)}")
        print(f"Probabilidades: {{ {', '.join(f'{s!r}: {p:.3f}' for s, p in probabilidades(texto).items())} }}")
        print(f"Entropía H = {entropia(texto):.4f} bits/símbolo\n")

    print("--- Comparación ---")
    resultado = comparar_entropias(repetitivo, variado)
    print(f"H(repetitivo) = {resultado['entropia_texto1']:.4f} bits")
    print(f"H(variado)    = {resultado['entropia_texto2']:.4f} bits")
    print(resultado["conclusion"])
