# `014` ¿Cuánto cuesta? El primer tren tardío

El **costo** de una función te dice cómo crece su trabajo cuando crece la lista. `n` es el número de elementos de la lista:

| Coste | Con 10 veces más elementos, el trabajo... |
| ----- | ----------------------------------------- |
| `"O(1)"` | no cambia |
| `"O(log n)"` | crece muy poco |
| `"O(n)"` | es unas 10 veces mayor |
| `"O(n log n)"` | es algo más de 10 veces mayor |
| `"O(n²)"` | es unas 100 veces mayor |

Siempre pensamos en el **peor caso**. Aquí es una hora posterior a la del último tren.

## 📝 Instrucciones:

1. Lee `first_train_after` en `app.py`. No tienes que cambiarla.

2. Haz clic en **Run**. El programa cuenta las comparaciones con 10, 100 y 1000 trenes.

3. Escribe su costo en la variable `cost`, con uno de los cinco textos de la tabla.

## 💡 Pistas:

+ Mira cuánto crece ese número de una línea a la siguiente.

+ Los trenes están ordenados por hora. ¿Cuántos quedan por mirar después de cada vuelta del `while`?
