---
title: "Ejercicio 5: Más variables e impresión"
source: "http://learnrubythehardway.org/book/ex5.html"
order: 8
---

# Ejercicio 5: Más variables e impresión

Ahora escribiremos aún más variables y las imprimiremos. Cada vez que pones `"` (comillas dobles) alrededor de un fragmento de texto, has estado creando una *cadena*. Una cadena es la forma en que creas algo que tu programa podría darle a un humano. Imprime cadenas, guarda cadenas en archivos, envía cadenas a servidores web y muchas otras cosas.

Las cadenas son realmente útiles, por lo que en este ejercicio aprenderá cómo crear cadenas que tengan variables incrustadas. Incrustas variables dentro de una cadena usando una secuencia especial `#{}` y luego colocas la variable que deseas dentro de los caracteres `{}`. Esto le dice a Ruby: "Oye, es necesario formatear esta cadena. Pon estas variables allí".

Como siempre, simplemente escribe esto incluso si no lo entiendes y hazlo exactamente igual.

```ruby
my_name = 'Zed A. Shaw'
my_age = 35 # not a lie in 2009
my_height = 74 # inches
my_weight = 180 # lbs
my_eyes = 'Blue'
my_teeth = 'White'
my_hair = 'Brown'

puts "Let's talk about #{my_name}."
puts "He's #{my_height} inches tall."
puts "He's #{my_weight} pounds heavy."
puts "Actually that's not too heavy."
puts "He's got #{my_eyes} eyes and #{my_hair} hair."
puts "His teeth are usually #{my_teeth} depending on the coffee."

# this line is tricky, try to get it exactly right
puts "If I add #{my_age}, #{my_height}, and #{my_weight} I get #{my_age + my_height + my_weight}."
```

## Qué deberías ver

```console
$ ruby ex5.rb
Let's talk about Zed A. Shaw.
He's 74 inches tall.
He's 180 pounds heavy.
Actually that's not too heavy.
He's got Blue eyes and Brown hair.
His teeth are usually White depending on the coffee.
If I add 35, 74, and 180 I get 289.
```

## Ejercicios de práctica

1. Cambia todas las variables para que no haya ningún `my_` delante de cada una. Asegúrate de cambiar el nombre en todas partes, no solo donde usó `=` para configurarlo.
2. Intenta escribir algunas variables que conviertan pulgadas y libras en centímetros y kilogramos. No te limites a escribir las medidas. Resuelve las matemáticas en Ruby.

## Preguntas frecuentes

**¿Puedo hacer una variable como esta: `1 = 'Zed Shaw'`?**

No, `1` no es un nombre de variable válido. Necesitan comenzar con un carácter, por lo que `a1` funcionaría, pero `1` no.

**¿Por qué esto no tiene sentido para mí?**

Intenta convertir los números de este script en sus medidas. Es extraño, pero hablar de ti mismo hará que parezca más real. Además, estás empezando por lo que no tendrá mucho sentido. Sigue adelante y más ejercicios te lo explicarán más.
