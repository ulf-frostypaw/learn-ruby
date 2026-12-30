---
title: "Ejercicio 4: Variables y Nombres"
source: "http://learnrubythehardway.org/book/ex4.html"
order: 7
---

# Ejercicio 4: Variables y Nombres

Ahora puedes imprimir cosas con `puts` y puedes hacer cálculos. El siguiente paso es aprender sobre las variables. En programación, una variable no es más que el nombre de algo, similar a cómo mi nombre "Zed" es el nombre de "El humano que escribió este libro". Los programadores usan estos nombres de variables para que tu código se lea más como en inglés y porque tienen pésima memoria. Si no usaban buenos nombres para las cosas en su software, se perderían cuando intentaran leer tu código nuevamente.

Si te quedas atascado en este ejercicio, recuerda los trucos que te han enseñado hasta ahora para encontrar diferencias y centrarte en los detalles:

1. Escribe un comentario encima de cada línea explicándote qué hace en inglés.
2. Lee tu archivo `.rb` al revés.
3. Lee tu archivo `.rb` en voz alta, diciendo incluso los caracteres.

```ruby
cars = 100
space_in_a_car = 4.0
drivers = 30
passengers = 90
cars_not_driven = cars - drivers
cars_driven = drivers
carpool_capacity = cars_driven * space_in_a_car
average_passengers_per_car = passengers / cars_driven


puts "There are #{cars} cars available."
puts "There are only #{drivers} drivers available."
puts "There will be #{cars_not_driven} empty cars today."
puts "We can transport #{carpool_capacity} people today."
puts "We have #{passengers} to carpool today."
puts "We need to put about #{average_passengers_per_car} in each car."
```

> **Nota**
>
> El `_` en `space_in_a_car` se llama `underscore character`. Descubra cómo escribirlo si aún no lo sabe. Usamos mucho este carácter para poner un espacio imaginario entre palabras en nombres de variables.

## Qué deberías ver

```console
$ ruby ex4.rb
There are 100 cars available.
There are only 30 drivers available.
There will be 70 empty cars today.
We can transport 120.0 people today.
We have 90 to carpool today.
We need to put about 3 in each car.
```

## Ejercicios de práctica

Cuando escribí este programa la primera vez tuve un error y Ruby me lo contó así:

```
There are 100 cars available.
There are only 30 drivers available.
There will be 70 empty cars today.
ex4.rb:14: undefined local variable or method `carpool_capacity' for
    main:Object (NameError)
```

Explica este error con tus propias palabras. Asegúrate de utilizar números de línea y explique por qué.

Aquí hay más ejercicios de práctica:

1. Usé 4.0 para `space_in_a_car`, pero ¿es necesario? ¿Qué pasa si son solo 4?
2. Recuerda que 4.0 es un número `floating point`. Es sólo un número con un punto decimal y necesitas 4,0 en lugar de sólo 4 para que sea punto flotante.
3. Escribe comentarios encima de cada una de las asignaciones de variables.
4. Asegúrate de saber cómo se llama `=` (igual a) y que su propósito es dar nombres a los datos (números, cadenas, etc.) (`cars_driven`, `passengers`).
5. Recuerda que `_` es un carácter de subrayado.
6. Intenta ejecutar `ruby` desde la Terminal como una calculadora como lo hizo antes y use nombres de variables para hacer sus cálculos. Los nombres de variables populares también son `i`, `x` y `j`.

## Preguntas frecuentes

**¿Cuál es la diferencia entre `=` (simple-igual) y `==` (doble-igual)?**

El `=` (simple-igual) asigna el valor de la derecha a una variable de la izquierda. El `==` (doble igual) prueba si dos cosas tienen el mismo valor. Aprenderá sobre esto en el Ejercicio 27.

**¿Podemos escribir `x=100` en lugar de `x = 100`?**

Puedes, pero es de mala educación. Debe agregar espacio alrededor de operadores como este para que sea más fácil de leer.

**¿Qué quieres decir con "leer el archivo al revés"?**

Muy sencillo. Imagine que tiene un archivo con 16 líneas de código. Empieza en la línea 16 y compárelo con mi archivo en la línea 16. Luego hágalo nuevamente durante la línea 15, y así sucesivamente hasta que haya leído todo el archivo al revés.

**¿Por qué usaste `4.0` para `space_in_a_car`?**

Es principalmente para que luego puedas descubrir qué es un número de coma flotante y hacer esta pregunta. Ver Los ejercicios de práctica.
