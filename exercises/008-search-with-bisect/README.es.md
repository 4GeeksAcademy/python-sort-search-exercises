# `008` Buscar con bisect

Ya sabes cómo funciona una búsqueda binaria, así que ahora puedes usar la que incluye Python: `bisect_left`.

Ten cuidado, porque responde otra pregunta. No te dice dónde **está** el número: te dice dónde **iría** para que la lista siga ordenada.

```py
from bisect import bisect_left

bisect_left([10, 20, 30], 20)  # 1: it is there
bisect_left([10, 20, 30], 25)  # 2: it is not there, it would go before the 30
bisect_left([10, 20, 30], 99)  # 3: it would go at the end, and that position doesn't exist
```

Después de preguntar, tienes que comprobar si el número está de verdad.

## 📝 Instrucciones:

1. Completa `find_number(numbers, target)`. Recibe una lista ordenada y retorna la posición de `target`, o `-1` si no está.

2. Usa `bisect_left`. Con 1,000 números, tu función no puede mirarlos todos.

## 📎 Ejemplo:

```py
print(find_number([10, 20, 30], 20))  # 1
print(find_number([10, 20, 30], 25))  # -1
print(find_number([10, 20, 30], 99))  # -1
```

## 💡 Pista:

+ Hay dos comprobaciones: que la posición exista (`position < len(numbers)`) y que tenga el número que buscas. La primera va primero.
