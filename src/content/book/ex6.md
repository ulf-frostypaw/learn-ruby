---
title: "Ejercicio 6: Cadenas y texto"
source: "http://learnrubythehardway.org/book/ex6.html"
order: 9
---

# Ejercicio 6: Cadenas y texto

Mientras has estado escribiendo cadenas, todavía no sabes lo que hacen. En este ejercicio creamos un montón de variables con cadenas complejas para que puedas ver para qué sirven. Primero una explicación de las cuerdas.

Una cadena suele ser un fragmento de texto que desea mostrarle a alguien o "exportar" fuera del programa que está escribiendo. Ruby sabe que quieres que algo sea una cadena cuando colocas `"` (comillas dobles) o `'` (comillas simples) alrededor del texto. Viste esto muchas veces con el uso de `puts` cuando colocaste el texto que deseas colocar dentro de la cadena dentro de `"` después de `puts` para imprimir la cadena.

Las cadenas pueden contener cualquier número de variables que estén en tu script Ruby. Recuerda que una variable es cualquier línea de código en la que establece un nombre `=` (igual) a un valor. En el código de este ejercicio, `types_of_people = 10` crea una variable denominada `types_of_people` y la establece `=` (igual) a `10`. Puedes poner eso en cualquier cadena con `#{types_of_people}`.

Ahora escribiremos un montón de cadenas, variables y formatos, y los imprimiremos. También practicará el uso de nombres de variables cortos y abreviados. A los programadores les encanta ahorrar tiempo a su costa mediante el uso de nombres de variables molestos, cortos y crípticos, así que comencemos a leerlos y escribirlos desde el principio.

```ruby
types_of_people = 10
x = "There are #{types_of_people} types of people."
binary = "binary"
do_not = "don't"
y = "Those who know #{binary} and those who #{do_not}."

puts x
puts y

puts "I said: #{x}."
puts "I also said: '#{y}'."

hilarious = false
joke_evaluation = "Isn't that joke so funny?! #{hilarious}"

puts joke_evaluation

w = "This is the left side of..."
e = "a string with a right side."

puts w + e
```

## Qué deberías ver

```console
$ ruby ex6.rb
There are 10 types of people.
Those who know binary and those who don't.
I said: There are 10 types of people..
I also said: 'Those who know binary and those who don't.'.
Isn't that joke so funny?! false
This is the left side of...a string with a right side.
```

## Ejercicios de práctica

2. Revise este programa y escriba un comentario encima de cada línea explicándolo.
3. Encuentra todos los lugares donde se coloca una cuerda dentro de una cuerda.
4. ¿Estás seguro de que solo hay cuatro plazas? ¿Cómo lo sabes? Quizás me guste mentir.
5. Explique por qué al sumar las dos cadenas `w` y `e` con `+` se obtiene una cadena más larga.
6. ¿Qué sucede cuando cambia las cadenas para usar `'` (comillas simples) en lugar de `"` (comillas dobles)? ¿Todavía funcionan? Intenta adivinar por qué.

## Preguntas frecuentes

**Si te pareció gracioso el chiste, ¿podrías escribir `hilarious = true`?**

Sí, y aprenderá más sobre estos valores booleanos en el Ejercicio 27.
