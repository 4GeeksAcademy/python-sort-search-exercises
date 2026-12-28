# `013` ¿Cuánto cuesta? Nombres repetidos

El **costo** de una función te dice cómo crece su trabajo cuando crece la lista. `n` es el número de elementos de la lista:

| Coste | Con 10 veces más elementos, el trabajo... |
| ----- | ----------------------------------------- |
| `"O(1)"` | no cambia |
| `"O(log n)"` | crece muy poco |
| `"O(n)"` | es unas 10 veces mayor |
| `"O(n log n)"` | es algo más de 10 veces mayor |
| `"O(n²)"` | es unas 100 veces mayor |

Siempre pensamos en el **peor caso**. Aquí es una lista sin nombres repetidos, porque la función tiene que comprobarlo todo.

## 📝 Instrucciones:

1. Lee `has_repeated_names` en `app.py`. No tienes que cambiarla.

2. Haz clic en **Run**. El programa cuenta las comparaciones con 10, 100 y 1000 nombres.

3. Escribe su costo en la variable `cost`, con uno de los cinco textos de la tabla.

## 💡 Pistas:

+ Mira cuánto crece el número de comparaciones de una línea a la siguiente.

+ Para escribir `²`, cópialo de la tabla. También se acepta `"O(n^2)"`.
