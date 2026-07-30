""" 
Idea matemática
----------------
Cada letra ocupa una posición p en {0, 1, ..., 25} dentro del alfabeto.
Cifrar con desplazamiento k es sumar en aritmética modular 26:

    E(p) = (p + k) mod 26

Descifrar significa en este caso aplicar la operación inversa, que en un grupo cíclico
de 26 rotaciones simplemente es sumar el contrario de k:

    D(p) = (p - k) mod 26  =  E(p, -k)

Por eso "descifrar con clave k" es lo mismo que "cifrar con clave -k":
el cifrado es una función biyectiva de Z_26 en Z_26 y su inversa es
otro corrimiento.

El ataque de fuerza bruta funciona porq el espacio de claves es
pequeño (solo 25 desplazamientos no triviales), así que probar
todas las opciones y leer cuál da un texto con sentido es facil
para un computador o incluso manualmente
"""

from typing import Dict

TAMANO_ALFABETO = 26


def cifrar(texto: str, k: int) -> str:
    """Desplaza cada letra alfabética k posiciones (mod 26)."""

    letras_cifradas = []
    for caracter in texto:
        if caracter.isalpha():
            origen = ord('A') if caracter.isupper() else ord('a')
            posicion = ord(caracter) - origen
            nueva_posicion = (posicion + k) % TAMANO_ALFABETO
            letras_cifradas.append(chr(origen + nueva_posicion))
        else:
            letras_cifradas.append(caracter)
    return "".join(letras_cifradas)


def descifrar(texto: str, k: int) -> str:
    """Recupera el texto original invirtiendo el desplazamiento."""
    return cifrar(texto, -k)


def fuerza_bruta(texto_cifrado: str) -> Dict[int, str]:
    """Prueba los 25 desplazamientos posibles sin conocer la clave real.

    Devuelve un diccionario {k: texto_candidato} para que se pueda
    inspeccionar cuál candidato tiene sentido semántico.
    """
    return {
        k: descifrar(texto_cifrado, k)
        for k in range(1, TAMANO_ALFABETO)
    }


if __name__ == "__main__":
    print("=== Punto 1: Cifrado César ===\n")

    original = "HOLA UNAL"
    k = 3
    cifrado = cifrar(original, k)
    recuperado = descifrar(cifrado, k)

    print(f"Texto original:       {original}")
    print(f"Cifrado (k={k}):        {cifrado}")
    print(f"Descifrado de vuelta: {recuperado}")

    print("\n--- Ataque de fuerza bruta sobre el texto cifrado ---")
    for clave, intento in fuerza_bruta(cifrado).items():
        marca = "  <-- coincide con el original" if intento == original else ""
        print(f"k={clave:>2}: {intento}{marca}")
