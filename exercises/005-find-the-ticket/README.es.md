# `005` Encontrar la entrada

Tienes un montón de entradas **sin ningún orden** y buscas una. La única forma es mirarlas una por una, desde la primera, hasta encontrarla. Eso es una **búsqueda lineal**.

### ¿Qué cuenta como una comparación?

**Cada entrada que miras cuenta como una**, incluida la que buscabas.

Buscar `"C7"` en `["A3", "F1", "C7", "B2"]`:

| Entrada | ¿Es `"C7"`? | Comparaciones |
| ------- | ----------- | ------------- |
| `"A3"` | no | 1 |
| `"F1"` | no | 2 |
| `"C7"` | sí, parar | 3 |

El resultado es la posición `2` con `3` comparaciones.

## 📝 Instrucciones:

1. Completa `find_ticket(tickets, target)`. Retorna dos valores: la posición de la entrada y el número de comparaciones.

2. Cuando encuentres la entrada, deja de buscar. Si está repetida, retornas la primera.

3. Si la entrada no está, la posición es `-1`.

4. Usa un bucle, sin `in` ni `index`: aquí quieres contar.

## 📎 Ejemplo:

```py
print(find_ticket(["A3", "F1", "C7", "B2"], "C7"))  # (2, 3)
print(find_ticket(["A3", "F1", "C7", "B2"], "Z9"))  # (-1, 4)
print(find_ticket([], "C7"))  # (-1, 0)
```

## 💡 Pistas:

+ `enumerate(tickets)` te da la posición y la entrada.

+ Un `return` dentro del bucle termina la función en ese momento.
