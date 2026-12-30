---
title: "Ejercicio 9: Imprimir, imprimir, imprimir"
source: "http://learnrubythehardway.org/book/ex9.html"
order: 12
---

# Ejercicio 9: Imprimir, imprimir, imprimir

A estas alturas ya deberías darte cuenta de que el patrón de este libro consiste en usar más de un ejercicio para enseñarte algo nuevo. Empiezo con código que quizá no entiendas, y luego más ejercicios explican el concepto. Si no entiendes algo ahora, lo entenderás más adelante a medida que completes más ejercicios. Anota lo que no entiendas y sigue adelante.

```ruby
# Here's some new strange stuff, remember type it exactly.

days = "Mon Tue Wed Thu Fri Sat Sun"
months = "Jan\nFeb\nMar\nApr\nMay\nJun\nJul\nAug"

puts "Here are the days: #{days}"
puts "Here are the months: #{months}"

puts %q{
There's something going on here.
With this weird quote
We'll be able to type as much as we like.
Even 4 lines if we want, or 5, or 6.
}
```

## Qué deberías ver

```console
$ ruby ex9.rb
Here are the days: Mon Tue Wed Thu Fri Sat Sun
Here are the months: Jan
Feb
Mar
Apr
May
Jun
Jul
Aug

There's something going on here.
With this weird quote
We'll be able to type as much as we like.
Even 4 lines if we want, or 5, or 6.
```

## Ejercicios de práctica

Repite el ejercicio de práctica del Ejercicio 7.

## Preguntas frecuentes

**¿Y si quisiera que los meses empezaran en una línea nueva?**

Simplemente empieza el string con `\n` así:

```
"\nJan\nFeb\nMar\nApr\nMay\nJun\nJul\nAug"
```

**¿Es malo que mis errores sean siempre errores de ortografía?**

La mayoría de los errores de programación al principio (e incluso más adelante) son simples errores de ortografía, erratas o confusiones al poner cosas sencillas en el orden correcto.
