# `015` ¿Cuánto cuesta? Invitados con entrada

El **coste** de una función te dice cómo crece su trabajo cuando crece la lista. `n` es el número de elementos de la lista:

| Coste | Con 10 veces más elementos, el trabajo... |
| ----- | ----------------------------------------- |
| `"O(1)"` | no cambia |
| `"O(log n)"` | crece muy poco |
| `"O(n)"` | es unas 10 veces mayor |
| `"O(n log n)"` | es algo más de 10 veces mayor |
| `"O(n²)"` | es unas 100 veces mayor |

Siempre pensamos en el **peor caso**. Aquí hay tantos invitados como entradas, y `n` es ese número.

## 📝 Instrucciones:

1. Lee `count_guests_with_ticket` en `app.py`. No tienes que cambiarla.

2. Haz clic en **Run**. El programa cuenta las comparaciones con 10, 100 y 1,000 invitados.

3. Escribe su coste en la variable `cost`, con uno de los cinco textos de la tabla.

## 💡 Pistas:

+ Mira cuánto crece ese número de una línea a la siguiente.

+ Mira qué pasa con **un** invitado y después multiplícalo por el número de invitados. Ordenar una lista con `sorted` tiene este mismo coste.
