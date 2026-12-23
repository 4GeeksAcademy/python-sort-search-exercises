# `001` Primero el más barato

`sorted(numbers)` retorna una lista nueva en orden. Pero si la lista tiene diccionarios, Python no sabe cómo ordenarlos: ¿por nombre? ¿por precio?

Se lo dices con `key`. Es una función que recibe **un elemento** y retorna el valor que se compara. Es tan corta que se suele escribir con una `lambda`, una función sin nombre:

```py
people = [{"name": "Eva", "age": 40}, {"name": "Tom", "age": 25}]
sorted(people, key=lambda person: person["age"])  # Tom, Eva
```

Puedes leerlo así: "ordena las personas; para compararlas, usa la edad de cada una".

## 📝 Instrucciones:

1. Completa `cheapest_first(products)`. Retorna una lista nueva con los mismos productos, del precio más bajo al más alto.

2. No cambies la lista que recibes.

## 📎 Resultado esperado:

```text
Pen 1.2
Notebook 3.5
Backpack 38
```

## 💡 Pista:

+ Dentro de la `lambda`, cada elemento es un diccionario con `name` y `price`.
