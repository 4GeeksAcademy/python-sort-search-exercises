# `006` Todas las coincidencias

Ahora quieres **todos** los días en que llovió, no solo el primero. La búsqueda cambia: cuando encuentras uno no puedes parar, porque puede haber más.

### ¿Qué cuenta como una comparación?

Igual que antes, **cada elemento que miras cuenta como una**.

Buscar `"rain"` en `["rain", "sun", "rain"]`:

| Posición | Elemento | Coincidencias hasta ahora | Comparaciones |
| -------- | -------- | ------------------------- | ------------- |
| 0 | `"rain"` | `[0]` | 1 |
| 1 | `"sun"` | `[0]` | 2 |
| 2 | `"rain"` | `[0, 2]` | 3 |

## 📝 Instrucciones:

1. Completa `find_all(items, target)`. Retorna dos valores: una lista con **todas** las posiciones de `target` y el número de comparaciones.

2. Si no hay coincidencias, la lista está vacía.

3. Mira las comparaciones. ¿Cambia el número cuando el elemento aparece muchas veces o cuando no está?

## 📎 Ejemplo:

```py
print(find_all(["rain", "sun", "rain"], "rain"))  # ([0, 2], 3)
print(find_all(["rain", "sun", "rain"], "snow"))  # ([], 3)
```

## 💡 Pista:

+ El `return` va después del bucle, no dentro.
