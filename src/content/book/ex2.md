---
title: "Ejercicio 2: Comentarios y caracteres de almohadilla"
source: "http://learnrubythehardway.org/book/ex2.html"
order: 5
---

# Ejercicio 2: Comentarios y caracteres de almohadilla

Los comentarios son muy importantes en tus programas. Se utilizan para indicarle qué hace algo en inglés y para desactivar partes de tu programa si necesita eliminarlas temporalmente. Así es como se usan los comentarios en Ruby:

```ruby
# A comment, this is so you can read your program later.
# Anything after the # is ignored by ruby.

puts "I could have code like this." # and the comment after is ignored

# You can also use a comment to "disable" or comment out a piece of code:
# puts "This won't run."

puts "This will run."
```

De ahora en adelante, escribiré código como este. Es importante que comprendas que no todo tiene que ser literal. Su pantalla y tu programa pueden verse visualmente diferentes, pero lo importante es el texto que escribe en el archivo que está escribiendo en tu editor de texto. De hecho, podría trabajar con cualquier editor de texto y los resultados serían los mismos.

## Qué deberías ver

```console
$ ruby ex2.rb
I could have code like this.
This will run.
```

De nuevo, no os voy a mostrar capturas de pantalla de todos los terminales posibles. Debe comprender que lo anterior no es una traducción literal de cómo debería verse visualmente su salida, pero el texto entre la primera línea `$ ruby ...` y la última línea `$` será en lo que se concentrará.

## Ejercicios de práctica

1. Averigua si tenías razón acerca de lo que hace el carácter # y asegúrate de saber cómo se llama (carácter octothorpe o libra).
2. Toma tu archivo `ex2.rb` y revise cada línea hacia atrás. Empieza en la última línea y verifique cada palabra al revés con lo que debería haber escrito.
3. ¿Encontraste más errores? Arréglalos.
4. Lee en voz alta lo que escribiste arriba, incluyendo decir cada carácter por su nombre. ¿Encontraste más errores? Arréglalos.

## Preguntas frecuentes

**¿Estás seguro de que `#` se llama carácter de almohadilla?**

Lo llamo octothorpe porque es el único nombre que ningún país usa y que funciona en todos los países. Cada país piensa que el nombre de este carácter es al mismo tiempo la forma más importante de hacerlo y la única forma de hacerlo. Para mí esto es simplemente arrogancia y, en realidad, deberían relajarse y concentrarse en cosas más importantes como aprender a codificar.

**¿Por qué no se ignora el `#` en `puts "Hi # there."`?**

El `#` en ese código está dentro de una cadena, por lo que se colocará en la cadena hasta que se llegue al carácter final `"`. Los caracteres de almohadilla en una cadena se consideran solo caracteres, no comentarios.

**¿Cómo comento varias líneas?**

Pon un `#` delante de cada uno.

**No sé cómo escribir un carácter `#` en el teclado de mi país. ¿Cómo hago eso?**

Algunos países utilizan la tecla Alt y combinaciones de otras teclas para imprimir caracteres extraños a su idioma. Tendrás que buscar en línea en un motor de búsqueda para ver cómo escribirlo.

**¿Por qué tengo que leer el código al revés?**

Es un truco para hacer que tu cerebro no le dé significado a cada parte del código, y al hacerlo, procesas cada pieza exactamente. Esto detecta errores y es una técnica útil de verificación de errores.
