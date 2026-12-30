---
title: "Ejercicio 3: Números y Matemáticas"
source: "http://learnrubythehardway.org/book/ex3.html"
order: 6
---

# Ejercicio 3: Números y Matemáticas

Cada lenguaje de programación tiene algún tipo de forma de hacer números y matemáticas. No se preocupe: los programadores mienten frecuentemente acerca de ser genios de las matemáticas cuando en realidad no lo son. Si fueran genios de las matemáticas, estarían haciendo matemáticas, no escribiendo marcos web con errores para poder conducir autos de carreras.

Este ejercicio tiene muchos símbolos matemáticos. Vamos a nombrarlos de inmediato para que sepas cómo se llaman. Mientras escribe este, di el nombre. Cuando decirlas te parezca aburrido, puedes dejar de decirlas. Aquí están los nombres:

- `+` más
- `-` menos
- Barra `/`
- Asterisco `*`
- `%` por ciento
- `<` menos que
- `>` mayor que
- `<=` menos que igual
- `>=` mayor que igual

¿Notas cómo faltan las operaciones? Después de escribir el código para este ejercicio, regrese y averigüe qué hace cada uno de ellos y complete la tabla. Por ejemplo, `+` realiza sumas.

```ruby
puts "I will now count my chickens:"

puts "Hens #{25 + 30 / 6}"
puts "Roosters #{100 - 25 * 3 % 4}"

puts "Now I will count the eggs:"

puts 3 + 2 + 1 - 5 + 4 % 2 - 1 / 4 + 6

puts "Is it true that 3 + 2 < 5 - 7?"

puts 3 + 2 < 5 - 7

puts "What is 3 + 2? #{3 + 2}"
puts "What is 5 - 7? #{5 - 7}"

puts "Oh, that's why it's false."

puts "How about some more."

puts "Is it greater? #{5 > -2}"
puts "Is it greater or equal? #{5 >= -2}"
puts "Is it less or equal? #{5 <= -2}"
```

Asegúrate de escribir esto exactamente antes de ejecutarlo. Compare cada línea de tu archivo con mi archivo.

> **Nota**
>
> El uso de `#{3+2}` en el código anterior es cómo se insertan cálculos de Ruby en strings. Puede colocar cualquier cosa que sea código Ruby entre los caracteres `{` (corchete izquierdo) y `}` (corchete derecho) y Ruby lo ejecutará y colocará el resultado allí en lugar de esos caracteres. Puede que no tenga mucho sentido en este momento, pero lo usarás cada vez más en el libro y comenzarás a comprenderlo a medida que trabajes.

## Qué deberías ver

```console
$ ruby ex3.rb
I will now count my chickens:
Hens 30
Roosters 97
Now I will count the eggs:
7
Is it true that 3 + 2 < 5 - 7?
false
What is 3 + 2? 5
What is 5 - 7? -2
Oh, that's why it's false.
How about some more.
Is it greater? true
Is it greater or equal? true
Is it less or equal? false
```

## Ejercicios de práctica

1. Encima de cada línea, usa el `#` para escribirse un comentario explicando lo que hace la línea.
2. ¿Recuerdas en el Ejercicio 0 cuando iniciaste `irb`? Inicie `irb` de esta manera nuevamente y, usando los operadores matemáticos, usa Ruby como calculadora.
3. Encuentre algo que necesite para calcular y escriba un nuevo archivo `.rb` que lo haga.
4. Vuelve a escribir `ex3.rb` para usar números de punto flotante para que sea más preciso. 20.0 es punto flotante.

## Preguntas frecuentes

**¿Por qué el carácter `%` es un "módulo" y no un "porcentaje"?**

Básicamente, así es como los diseñadores eligieron usar ese símbolo. En escritura normal, es correcto leerlo como "porcentaje". En programación, este cálculo normalmente se realiza con una división simple y el operador `/`. El módulo `%` es una operación diferente que casualmente usa el símbolo `%`.

**¿Cómo funciona `%`?**

Otra forma de decirlo es "X dividido por Y y queda J". Por ejemplo, "100 dividido por 16 y quedan 4". El resultado de `%` es la parte J o la parte restante.

**¿Cuál es el orden de las operaciones?**

En Estados Unidos utilizamos un acrónimo llamado PEMDAS que significa Paréntesis Exponentes Multiplicación División Suma Resta. Ese es el orden que sigue Ruby también. El error que comete la gente con `PEMDAS` es pensar que se trata de un orden estricto, como en "Haga P, luego E, luego M, luego D, luego A, luego S". El orden real es hacer la multiplicación *y* división (M&D) en un solo paso, de izquierda a derecha, *luego* hacer la suma y la resta en un solo paso, de izquierda a derecha. Entonces, podrías reescribir `PEMDAS` como `PE(M&D)(A&S)`.
