# `007` Búsqueda binaria

Una búsqueda lineal mira los elementos uno por uno. Si la lista está **ordenada**, hay una forma más rápida: mirar el del medio y descartar la mitad de la lista cada vez.

1. `low` es la primera posición y `high` es la última.
2. El medio es `(low + high) // 2`.
3. Si el elemento del medio es el que buscas, has terminado.
4. Si es menor, sigue por la derecha: `low = middle + 1`. Si es mayor, sigue por la izquierda: `high = middle - 1`.
5. Cuando `low` es mayor que `high`, el elemento no está en la lista.

### ¿Qué cuenta como una comparación?

**Cada elemento del medio que miras cuenta como una**, aunque tu código lo compare dos veces, con `==` y con `<`.

Al buscar `7` en `[1, 3, 5, 7, 9]`:

| Paso | `low` | `high` | `middle` | Elemento | Qué ocurre |
| ---- | ----- | ------ | -------- | -------- | ---------- |
| 1 | 0 | 4 | 2 | 5 | es menor, sigue por la derecha |
| 2 | 3 | 4 | 3 | 7 | encontrado |

El resultado es la posición `3` con `2` comparaciones. Una búsqueda lineal necesitaría 4.

## 📝 Instrucciones:

1. Completa `binary_search(numbers, target)`. Recibe una lista ordenada y sin números repetidos.

2. Retorna dos valores: la posición y el número de comparaciones. Si el número no está en la lista, la posición es `-1`.

## 📎 Ejemplo:

```py
print(binary_search([1, 3, 5, 7, 9], 7))  # (3, 2)
print(binary_search([1, 3, 5, 7, 9], 4))  # (-1, 3)
print(binary_search([], 4))  # (-1, 0)
```

## 💡 Pistas:

+ No sabes cuántos pasos necesitas, así que usa un `while`.

+ Si tu programa no termina nunca, comprueba que `low` o `high` cambia en cada paso.

+ `return position, comparisons` retorna dos valores en una tupla.
