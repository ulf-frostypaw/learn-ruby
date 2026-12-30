---
title: "Ejercicio 7: Más impresión"
source: "http://learnrubythehardway.org/book/ex7.html"
order: 10
---

# Ejercicio 7: Más impresión

Ahora vamos a hacer un montón de ejercicios en los que simplemente escribes el código y lo ejecutas. No explicaré este ejercicio porque es más de lo mismo. El propósito es desarrollar tus habilidades. Nos vemos en unos cuantos ejercicios, y *¡no te saltes!* ¡No *pegues!*

```ruby
puts "Mary had a little lamb."
puts "Its fleece was white as #{'snow'}."
puts "And everywhere that Mary went."
puts "." * 10  # what'd that do?

end1 = "C"
end2 = "h"
end3 = "e"
end4 = "e"
end5 = "s"
end6 = "e"
end7 = "B"
end8 = "u"
end9 = "r"
end10 = "g"
end11 = "e"
end12 = "r"

# watch that print vs. puts on this line what's it do?
print end1 + end2 + end3 + end4 + end5 + end6
puts end7 + end8 + end9 + end10 + end11 + end12
```

## Qué deberías ver

```console
$ ruby ex7.rb
Mary had a little lamb.
Its fleece was white as snow.
And everywhere that Mary went.
..........
CheeseBurger
```

## Ejercicios de práctica

Para los próximos ejercicios, tendrá exactamente los mismos ejercicios de práctica.

1. Vuelve atrás y escribe un comentario sobre lo que hace cada línea.
2. Lee cada uno al revés o en voz alta para encontrar sus errores.
3. De ahora en adelante, cuando cometas errores, anota en un papel qué tipo de error cometiste.
4. Cuando pases al siguiente ejercicio, mira los errores que has cometido y trata de no cometerlos en este nuevo.
5. Recuerda que todo el mundo comete errores. Los programadores son como magos que engañan a todos haciéndoles creer que son perfectos y que nunca se equivocan, pero todo es una actuación. Cometen errores todo el tiempo.

## Preguntas frecuentes

**¿Por qué estás usando la variable llamada 'nieve'?**

En realidad, no es una variable: es solo una cadena con la palabra `snow`. Una variable no tendría comillas simples alrededor.

**¿Es normal escribir un comentario en inglés para cada línea de código como dices en el Ejercicio de estudio 1?**

No, escribes comentarios solo para explicar código difícil de entender o por qué hiciste algo. El por qué suele ser mucho más importante, y luego intentas escribir el código para que explique cómo se hace algo por sí solo. Sin embargo, a veces tienes que escribir un código tan desagradable para resolver un problema que necesita un comentario en cada línea. En este caso, te corresponde estrictamente practicar la traducción del código al inglés.

**¿Puedo usar comillas simples o dobles para crear una cadena o hacen cosas diferentes?**

En Ruby, `"` (comillas dobles) le dice a Ruby que reemplace las variables que encuentre con `#{}`, pero `'` (comillas simples) le dice a Ruby que deje la cadena en paz e ignore cualquier variable dentro de ella.
