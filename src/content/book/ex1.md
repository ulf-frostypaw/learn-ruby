---
title: "Ejercicio 1: Un buen primer programa"
source: "http://learnrubythehardway.org/book/ex1.html"
order: 4
---

# Ejercicio 1: Un buen primer programa

Deberías haber dedicado una buena cantidad de tiempo al Ejercicio 0 aprendiendo cómo instalar un editor de texto, ejecutar el editor de texto, ejecutar el terminal y trabajar con ambos. Si no lo has hecho, entonces no continúes. No lo pasarás bien. Esta es la única vez que comenzaré un ejercicio con una advertencia de que no debes saltarte ni adelantarte.

Escribe el siguiente texto en un único archivo llamado `ex1.rb`. Ruby funciona mejor con archivos que terminan en `.rb`.

```ruby
puts "Hello World!"
puts "Hello Again"
puts "I like typing this."
puts "This is fun."
puts "Yay! Printing."
puts "I'd much rather you 'not'."
puts 'I "said" do not touch this.'
```

Tu editor de texto `Atom` debería verse así en todas las plataformas:

![_static/ruby/osx_atom.png](/images/book/ruby/osx_atom.png)

No te preocupes si tu editor no luce exactamente igual; Aunque debería estar cerca. Es posible que tenga un encabezado de ventana ligeramente diferente, tal vez colores ligeramente diferentes, y el lado izquierdo de tu ventana `Atom` no dirá "zedshaw", sino que mostrará el directorio que utilizó para guardar tus archivos. Todas esas diferencias están bien.

Cuando cree este archivo, ten en cuenta estos puntos:

1. No escribí los números de línea de la izquierda. Están impresos en el libro, por lo que puedo hablar sobre líneas específicas diciendo: "Ver línea 5..." No se escriben números de línea en los scripts de Ruby.
2. Tengo el `puts` al principio de la línea y se ve exactamente igual que tengo en el `ex1.rb`. Exactamente significa exactamente, no más o menos lo mismo. Cada carácter debe coincidir para que funcione. El color no importa, sólo los caracteres que escribas.

En OSX Terminal o (tal vez) Linux *ejecute* el archivo escribiendo:

```console
ruby ex1.rb
```

Si lo hizo bien, debería ver el mismo resultado que yo en la sección *Qué deberías ver* de este ejercicio. Si no, algo has hecho mal. No, la computadora no está mal.

## Qué deberías ver

En macOS en la Terminal deberías ver esto:

![_static/ruby/osx_terminal_ex1.png](/images/book/ruby/osx_terminal_ex1.png)

En Windows en PowerShell deberías ver esto:

![_static/ruby/win_powershell_ex1.png](/images/book/ruby/win_powershell_ex1.png)

Es posible que vea nombres diferentes antes del comando `ruby ex1.rb`, pero lo importante es que escriba el comando y vea que el resultado es el mismo que el mío.

Si tiene un error, se verá así:

```
> ruby ex1.rb
ex1.rb:3: syntax error, unexpected tCONSTANT, expecting $end
puts "I like typing this."
```

Es importante que pueda leer estos mensajes de error porque cometerá muchos de estos errores. Incluso yo cometo muchos de estos errores. Miremos esto línea por línea.

1. Ejecutamos nuestro comando en la Terminal para ejecutar el script `ex1.rb`.
2. Ruby nos dice que el archivo `ex1.rb` tiene un error en la línea 3. El tipo de error es "error de sintaxis", y luego hay cierta jerga de programador que generalmente puedes ignorar.
3. Imprime la línea de código ofensiva para que la veamos.

## Ejercicios de práctica

Los ejercicios de práctica contienen cosas que deberías *intentar* hacer. Si no puedes, sáltatelo y vuelve más tarde.

Para este ejercicio, prueba estas cosas:

1. Haz que tu script imprima otra línea.
2. Haz que tu script imprima solo una de las líneas.
3. Coloca un carácter `#` (octothorpe) al principio de una línea. ¿Qué hizo? Intenta descubrir qué hace este carácter.

De ahora en adelante no explicaré cómo funciona cada ejercicio a menos que un ejercicio sea diferente.

> **Nota**
>
> Un "octothorpe" también se llama "libra", "hash", "malla" o cualquier número de nombres. Elige el que te haga relajarte.

## Preguntas frecuentes

Estas son preguntas *reales* que estudiantes reales han hecho al realizar este ejercicio.

**¿Cómo se obtienen colores en tu editor?**

Guarda tu archivo primero como un archivo `.rb`, como `ex1.rb`. Entonces tendrás color cuando escribas.

**Recibo `ruby: No such file or directory -- ex1.rb (LoadError)`.**

Debe estar en el mismo directorio que el archivo que creó. Asegúrate de usar el comando `cd` para ir allí primero. Por ejemplo, si guardó tu archivo en `lrthw/ex1.rb`, entonces haría `cd lrthw/` antes de intentar ejecutar `ruby ex1.rb`. Si no sabe qué significa esto, consulta el *Apéndice A*.
