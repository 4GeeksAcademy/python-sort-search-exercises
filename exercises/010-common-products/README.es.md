# `010` Productos en común

Dos tiendas quieren saber qué productos venden las dos. El programa funciona, pero compara **cada** producto de la primera tienda con los de la segunda, desde el principio.

`product in second` con una lista hace lo mismo, aunque no veas el bucle: Python recorre la lista. Con un **set**, va directamente al producto.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado. Debe ser el mismo cuando termines.

2. Cambia `common_products(first, second)` para que no recorra toda la segunda lista por cada producto.

3. El resultado sigue siendo una lista, en el orden de la primera tienda. No hay productos repetidos en una tienda.

## 📎 Resultado esperado:

```text
['rice', 'milk']
```

## 💡 Pista:

+ Crea el set **una vez**, antes del bucle. Si lo creas dentro, vuelves a recorrer toda la lista en cada vuelta.
