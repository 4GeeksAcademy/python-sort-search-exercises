# `009` Pedidos y clientes

Una tienda quiere imprimir el nombre del cliente junto a cada pedido. El programa funciona, pero es lento: por **cada** pedido recorre la lista de clientes desde el principio.

Con 1000 pedidos y 1000 clientes, puede ser un millón de comparaciones.

Si primero creas un **diccionario** con el ID de cada cliente como clave, puedes encontrar cada nombre directamente, sin volver a recorrer la lista.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado. Debe ser el mismo cuando termines.

2. Cambia `add_customer_names(orders, customers)`:
   - Primero, recorre los clientes **una vez** y crea un diccionario: la clave es el ID y el valor es el nombre.
   - Después, recorre los pedidos y usa el diccionario para encontrar cada nombre.

3. Si un cliente no existe, el nombre es `"Unknown"`, como ahora.

## 📎 Resultado esperado:

```text
(101, 'Ana')
(102, 'Luis')
(103, 'Ana')
(104, 'Unknown')
```

## 💡 Pistas:

+ `names.get(customer_id, "Unknown")` retorna `"Unknown"` si la clave no está en el diccionario.

+ Los dos bucles van uno después del otro, no uno dentro del otro.
