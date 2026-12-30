---
title: "Ejercicio 8: Imprimir, imprimir"
source: "http://learnrubythehardway.org/book/ex8.html"
order: 11
---

# Ejercicio 8: Imprimir, imprimir

Ahora te voy a mostrar cómo crear una cadena de formato, pero en lugar de usar variables, usarás valores por sus nombres. Algo de esto es un poco más avanzado, pero no te preocupes: aprenderás qué significa todo esto más adelante. Solo escribe esto, haz que funcione y escribe un comentario encima de cada línea explicando qué significa.

```ruby
formatter = "%{first} %{second} %{third} %{fourth}"

puts formatter % {first: 1, second: 2, third: 3, fourth: 4}
puts formatter % {first: "one", second: "two", third: "three", fourth: "four"}
puts formatter % {first: true, second: false, third: true, fourth: false}
puts formatter % {first: formatter, second: formatter, third: formatter, fourth: formatter}

puts formatter % {
  first: "I had this thing.",
  second: "That you could type up right.",
  third: "But it didn't sing.",
  fourth: "So I said goodnight."
}
```

## Qué deberías ver

```console
$ ruby ex8.rb
1 2 3 4
one two three four
true false true false
%{first} %{second} %{third} %{fourth} %{first} %{second} %{third} %{fourth} %{first} %{second} %{third} %{fourth} %{first} %{second} %{third} %{fourth}
I had this thing. That you could type up right. But it didn't sing. So I said goodnight.
```

Estudia esto con atención e intenta ver cómo puse `formatter` dentro de `formatter`.

## Ejercicios de práctica

Repite el ejercicio de práctica del Ejercicio 7.

## Preguntas frecuentes

**¿Debo usar `%{}` o `#{}` para formatear?**

Casi siempre usarás `#{}` para formatear tus strings, pero hay ocasiones en las que quieres aplicar el mismo formato a varios valores. Ahí es cuando `%{}` resulta útil.

**¿Por qué tengo que poner comillas alrededor de "one" pero no alrededor de `true` o `false`?**

Ruby reconoce `true` y `false` como palabras clave que representan el concepto de verdadero y falso. Si les pones comillas, se convierten en strings y no funcionarán. Aprenderás más sobre cómo funcionan en el Ejercicio 27.
