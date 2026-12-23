# `002` Mejores puntuaciones

Hay dos formas de ordenar una lista y es fácil confundirlas:

| Código | Qué hace |
| ------ | -------- |
| `sorted(scores)` | retorna una lista **nueva**. La original sigue igual |
| `scores.sort()` | cambia la lista original y retorna `None` |

Las dos aceptan `reverse=True`, para ir de mayor a menor.

Un juego guarda sus puntuaciones en el orden en que jugó cada persona y necesita ese orden para otra cosa. No puedes cambiar esa lista.

## 📝 Instrucciones:

1. Completa `top_scores(scores, count)`. Retorna una lista con las `count` puntuaciones más altas, de mayor a menor.

2. Si hay menos puntuaciones que `count`, retorna todas.

3. La lista `scores` debe seguir igual después de llamar a la función.

## 📎 Resultado esperado:

```text
[95, 88, 88]
[70, 95, 88, 40, 88]
```

## 💡 Pista:

+ Un slice como `items[:3]` toma los tres primeros elementos, y no falla si hay menos.
