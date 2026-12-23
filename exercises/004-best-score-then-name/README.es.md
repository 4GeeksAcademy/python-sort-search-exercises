# `004` Mejor puntuación y después nombre

En la clasificación de un juego, la puntuación **más alta** va primero. Si dos jugadores tienen la misma, van en orden **alfabético**.

`reverse=True` no sirve aquí: daría la vuelta a las dos reglas y los nombres irían de la Z a la A.

El truco es cambiar el signo del número. Si 90 es mayor que 70, entonces `-90` es menor que `-70`, así que va primero.

## 📝 Instrucciones:

1. Completa `ranking(players)`. Recibe una lista de tuplas `(name, score)`. Retorna una lista nueva con las puntuaciones más altas primero y los empates en orden alfabético.

## 📎 Ejemplo:

```py
print(ranking([("Tom", 70), ("Eva", 90), ("Ana", 70)]))
# [('Eva', 90), ('Ana', 70), ('Tom', 70)]
```

## 💡 Pista:

+ La `key` retorna una tupla, como en el ejercicio anterior. Solo uno de sus dos valores necesita el signo menos.
