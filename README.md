# Taller 3 - Programación discreta

Matemáticas Discretas I · Universidad Nacional de Colombia

## Descripción

Este repositorio contiene la solución a los 10 puntos del Taller 3: criptografía
clásica y de clave pública, cómputo multipartita seguro (MPC), grafos, álgebra
de Boole, entropía de Shannon y un simulador básico de un qubit.

## Hecho por 

-Angel David Baez Camargo

## Lenguaje y requisitos

- **Lenguaje:** Python 3.10 o superior.
- **Librerías externas:** ninguna. Todo el código usa únicamente la librería
  estándar de Python (`math`, `cmath`, `heapq`, `itertools`, `random`,
  `collections`, `copy`). No se necesita `requirements.txt`.

## Estructura del repositorio

```
.
├── README.md
├── docs/
│   └── Documento_Explicacion.pdf
├── src/
│   ├── cripto/
│   │   ├── cifrado_cesar.py         # Punto 1
│   │   ├── rsa_juguete.py           # Punto 2
│   │   └── mpc_seguro.py            # Punto 3
│   ├── grafos/
│   │   ├── dijkstra.py              # Punto 4
│   │   ├── cierre_estacion.py       # Punto 5
│   │   └── coloreo_examenes.py      # Punto 6
│   ├── boole/
│   │   ├── tablas_verdad.py         # Punto 7
│   │   └── simplificacion_booleana.py  # Punto 8
│   ├── informacion/
│   │   └── entropia_shannon.py      # Punto 9
│   └── cuantica/
│       └── simulador_qubit.py       # Punto 10
└── tests/
    └── test_*.py                    # 4 pruebas por punto (mínimo pedido: 3)
```

## Cómo ejecutar cada ejercicio

Desde la raíz del repositorio:


| 1. Cifrado César | `python3 src/cripto/cifrado_cesar.py` |
| 2. RSA de juguete | `python3 src/cripto/rsa_juguete.py` |
| 3. MPC básico | `python3 src/cripto/mpc_seguro.py` |
| 4. Dijkstra | `python3 src/grafos/dijkstra.py` |
| 5. Cierre de estación | `cd src/grafos && python3 cierre_estacion.py` |
| 6. Coloreo de grafos | `python3 src/grafos/coloreo_examenes.py` |
| 7. Tablas de verdad | `python3 src/boole/tablas_verdad.py` |
| 8. Simplificación booleana | `python3 src/boole/simplificacion_booleana.py` |
| 9. Entropía de Shannon | `python3 src/informacion/entropia_shannon.py` |
| 10. Simulador de un qubit | `python3 src/cuantica/simulador_qubit.py` |

> Nota: el punto 5 importa funciones del punto 4 (`dijkstra.py`), por eso debe
> ejecutarse estando dentro de `src/grafos/` (o con esa carpeta en el
> `PYTHONPATH`).

## Cómo correr las pruebas

Cada archivo en `tests/` se puede correr de forma independiente:

```bash
cd tests
for f in test_*.py; do python3 "$f"; done
```

Cada uno imprime `todas las pruebas pasaron` si todo está en orden, o lanza un
`AssertionError` señalando qué falló.

## Documentación matemática

La explicación de la idea matemática de cada punto, cómo se ejecuta, qué
pruebas se hicieron y qué limitaciones tiene la solución está en
[`docs/Documento_Explicacion.pdf`]. El mismo
resumen también aparece como docstring al inicio de cada archivo en `src/`.
