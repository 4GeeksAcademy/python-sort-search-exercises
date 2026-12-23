# `011` ¿Cuánto cuesta? Rango de precios

El **coste** de una función te dice cómo crece su trabajo cuando crece la lista. `n` es el número de elementos de la lista:

| Coste | Con 10 veces más elementos, el trabajo... |
| ----- | ----------------------------------------- |
| `"O(1)"` | no cambia |
| `"O(log n)"` | crece muy poco |
| `"O(n)"` | es unas 10 veces mayor |
| `"O(n log n)"` | es algo más de 10 veces mayor |
| `"O(n²)"` | es unas 100 veces mayor |

Siempre pensamos en el **peor caso**. Aquí todos los casos son iguales, porque la función siempre mira todos los precios.

## 📝 Instrucciones:

1. Lee `price_range` en `app.py`. No tienes que cambiarla.

2. Haz clic en **Run**. El programa cuenta las comparaciones con 10, 100 y 1,000 precios.

3. Escribe su coste en la variable `cost`, con uno de los cinco textos de la tabla.

## 💡 Pistas:

+ Mira cuánto crece ese número de una línea a la siguiente.

+ Un bucle **después** de otro no es lo mismo que un bucle **dentro** de otro.
