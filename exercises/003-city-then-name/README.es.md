# `003` Ciudad y después nombre

En una lista de contactos ordenada por ciudad, muchas personas viven en la misma. ¿Quién va primero? Necesitas una segunda regla para los empates.

Python compara las tuplas de izquierda a derecha: solo mira el segundo valor si los primeros son iguales.

```py
("Lima", "Zoe") < ("Quito", "Ana")  # True: Lima goes before Quito
("Lima", "Ana") < ("Lima", "Zoe")  # True: same city, so it compares the names
```

Por eso la `key` puede retornar una **tupla**: primero la regla más importante y después la de los empates.

## 📝 Instrucciones:

1. Completa `sort_contacts(contacts)`. Retorna una lista nueva, ordenada por `city` y, en la misma ciudad, por `name`.

## 📎 Resultado esperado:

```text
Lima Ana
Lima Zoe
Quito Bruno
Quito Eva
```

## 💡 Pista:

+ Basta con un `sorted`. La `lambda` retorna dos valores entre paréntesis.
