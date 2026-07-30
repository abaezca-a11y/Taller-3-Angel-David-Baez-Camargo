"""
Idea matemática
----------------
RSA se apoya en tres hecos de aritmética modular:

1. Dado n = p*q con p, q primos, la función de Euler es
   phi(n) = (p-1)(q-1): cuenta cuántos números entre 1 y n son
   coprimos con n.

2. Si e es coprimo con phi(n), existe un inverso modular d tal que

       e * d ≡ 1 (mod phi(n))

   Ese d se calcula con el algoritmo de Euclides extendido, que además
   de dar el mcd(e, phi(n)) entrega los coeficientes de Bézout.

3. Por el teorema de Euler, elevar y volver a elevar módulo n
   "deshace" el cifrado:

       C ≡ M^e (mod n)          M ≡ C^d (mod n)

   Los primos p, q son fundamentales: sin ellos no se puede
   calcular phi(n) por lo tanto tampoco d, aunqu n sea público.
"""

from typing import Dict


def maximo_comun_divisor(a: int, b: int) -> int:
    """mcd por el algoritmo de Euclides clásico (iterativo)."""
    while b != 0:
        a, b = b, a % b
    return a


def euclides_extendido(a: int, b: int):
    """Devuelve (g, x, y) tales que a*x + b*y = g = mcd(a, b)."""
    if a == 0:
        return b, 0, 1
    g, x1, y1 = euclides_extendido(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return g, x, y


def inverso_modular(e: int, phi: int) -> int:
    """Calcula d tal que e*d ≡ 1 (mod phi), garantizando resultado positivo."""
    g, x, _ = euclides_extendido(e, phi)
    if g != 1:
        raise ValueError(f"e={e} no tiene inverso módulo phi={phi} (mcd != 1)")
    return (x % phi + phi) % phi


def generar_llaves(p: int, q: int, e: int) -> Dict[str, int]:
    """Construye n, phi(n) y la llave privada d a partir de p, q, e."""
    n = p * q
    phi = (p - 1) * (q - 1)

    if maximo_comun_divisor(e, phi) != 1:
        raise ValueError(f"e={e} inválido: mcd(e, phi(n)) debe ser 1")

    d = inverso_modular(e, phi)
    return {"n": n, "phi": phi, "d": d}


def cifrar(mensaje: int, e: int, n: int) -> int:
    """C ≡ M^e (mod n), usando exponenciación modular rápida."""
    return pow(mensaje, e, n)


def descifrar(cifrado: int, d: int, n: int) -> int:
    """M ≡ C^d (mod n)."""
    return pow(cifrado, d, n)


def demo_rsa(p: int, q: int, e: int, mensaje: int) -> Dict[str, int]:
    """Corre el flujo completo: llaves -> cifrado -> descifrado."""
    llaves = generar_llaves(p, q, e)
    c = cifrar(mensaje, e, llaves["n"])
    m_recuperado = descifrar(c, llaves["d"], llaves["n"])
    return {**llaves, "C": c, "M_original": mensaje, "M_recuperado": m_recuperado}


if __name__ == "__main__":
    print("=== Punto 2: RSA de juguete ===\n")

    # Caso obligatorio del taller
    resultado = demo_rsa(p=61, q=53, e=17, mensaje=65)
    print("Caso obligatorio (p=61, q=53, e=17, M=65):")
    for clave, valor in resultado.items():
        print(f"  {clave}: {valor}")

    print()
    # Un segundo ejemplo con primos distintos para mostrar que generaliza
    resultado2 = demo_rsa(p=17, q=23, e=7, mensaje=41)
    print("Segundo ejemplo (p=17, q=23, e=7, M=41):")
    for clave, valor in resultado2.items():
        print(f"  {clave}: {valor}")

    print("\n--- Validación de e inválido ---")
    try:
        generar_llaves(p=61, q=53, e=10)  # mcd(10, 3120) != 1
    except ValueError as error:
        print(f"Error esperado: {error}")
