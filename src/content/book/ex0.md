---
title: "Ejercicio 0: La configuración"
source: "http://learnrubythehardway.org/book/ex0.html"
order: 3
---

# Ejercicio 0: La configuración

Este ejercicio no tiene código. Es simplemente el ejercicio que debes completar para que tu computadora ejecute Ruby. Debe seguir estas instrucciones lo más exactamente posible. Por ejemplo, las computadoras macOS ya tienen Ruby 2, así que no instale Ruby 3 (ni ningún Ruby).

> **Advertencia**
>
> Si no sabe cómo usar `PowerShell` en Windows, `Terminal` en macOS o `bash` en Linux, primero debe aprenderlo. Primero debe hacer los ejercicios del Apéndice A antes de continuar con estos ejercicios.

## macos

Realice las siguientes tareas para completar este ejercicio:

1. Vaya a [https://atom.io/](https://atom.io/) con tu navegador, obtenga el editor de texto `Atom` e instálelo.
2. Coloca `Atom` (tu editor) en su base para que pueda acceder a él fácilmente.
3. Encuentra tu programa Terminal. Búscalo. Lo encontrarás.
4. Coloca su Terminal en su base también.
5. Ejecuta tu programa Terminal. No parecerá gran cosa.
6. En tu programa Terminal, ejecuta `ruby -v` para obtener su versión de Ruby.
7. Si `ruby` dice algo menos que "2.0", entonces tu Ruby es demasiado viejo. Tienes tres opciones en este punto:

   > 1. Actualiza su macOS a la última versión. Ahora es gratis así que no hay excusa.
   > 2. Vaya a [https://www.ruby-lang.org/en/downloads/](https://www.ruby-lang.org/en/downloads/) y pruebe uno de los instaladores allí.
   > 3. Pídele a un amigo que te ayude a instalar Ruby 2.x o superior.
8. Debería volver a aparecer un mensaje similar al que tenía antes de escribir `ruby -v`. Si no, descubre por qué.
9. Aprenda a crear un directorio en la Terminal.
10. Aprenda cómo cambiar a un directorio en la Terminal.
11. Usa tu editor para crear un archivo en este directorio. Creará el archivo, "Guardar" o "Guardar como..." y seleccionará este directorio.
12. Regrese a la Terminal usando solo el teclado para cambiar de ventana.
13. De vuelta en la Terminal, puede enumerar el directorio para ver el archivo recién creado.

### macOS: lo que deberías ver

Aquí estoy yo haciendo esto en mi computadora macOS en Terminal. Tu computadora puede ser diferente, pero debería ser similar a esta.

```console
Last login: Sat Apr 24 00:56:54 on ttys001
~ $ ruby -v
ruby 2.1.2p95 (2014-05-08 revision 45877) [x86_64-darwin11.0]
~ $ mkdir mystuff
~ $ cd mystuff
mystuff $ ls
# ... Use Atom here to edit test.txt....
mystuff $ ls
test.txt
mystuff $
```

## ventanas

1. Vaya a [https://atom.io](https://atom.io) con tu navegador, obtenga el editor de texto `Atom` e instálelo. No es necesario ser administrador para hacer esto.
2. Asegúrate de poder acceder a `Atom` fácilmente colocándolo en su escritorio y/o en `Quick Launch`. Ambas opciones están disponibles durante la configuración.
3. Ejecuta `PowerShell` desde el menú Inicio. Búscalo y simplemente presiona `Enter` para ejecutarlo.
4. Crea un acceso directo en su escritorio y/o `Quick Launch` para su comodidad.
5. Ejecuta tu programa `PowerShell` (al que llamaré Terminal más adelante). No parecerá gran cosa.
6. En tu programa `PowerShell` (Terminal), ejecuta `ruby -v`. Ejecutas cosas en la Terminal simplemente escribiendo el nombre del comando y presionando `Enter`.
   1. Si ejecuta `ruby` y no está allí (`ruby is not recognized..`). Instálelo desde [http://rubyinstaller.org/](http://rubyinstaller.org/) o [https://www.ruby-lang.org/en/downloads/](https://www.ruby-lang.org/en/downloads/).
   2. *Asegúrese* de instalar Ruby 2.0 o Ruby 2.1, pero *no* Ruby 1.8 o 1.9.
   3. Cierra `PowerShell` y luego inícielo nuevamente para asegurarse de que Ruby ahora se ejecute. Si no es así, es posible que sea necesario reiniciar.
   4. Ahora debería ver que `ruby -v` imprime una versión que es 2.1 o 2.0, no 1.9 o 1.8.
7. Debería volver a aparecer un mensaje similar al que tenía antes de escribir `ruby`. Si no, descubre por qué.
8. Aprenda a crear un directorio en `PowerShell` (Terminal).
9. Aprenda cómo cambiar a un directorio en `PowerShell` (Terminal).
10. Usa tu editor para crear un archivo en este directorio. Crea el archivo `Save` o `Save As...` y elija este directorio.
11. Regrese a `PowerShell` (Terminal) usando solo el teclado para cambiar de ventana. arriba si no puedes resolverlo.
12. De vuelta en `PowerShell` (Terminal), enumere el directorio para ver el archivo recién creado.

De ahora en adelante, cuando digo "Terminal" o "shell" me refiero a `PowerShell` y eso es lo que debes usar.

### Windows: lo que deberías ver

```console
> ruby -v
ruby 2.1.2p95 (2014-05-08 revision 45877)
> mkdir mystuff
> cd mystuff

... Here you would use Atom to make test.txt in mystuff ...

>
> dir
 Volume in drive C is
 Volume Serial Number is 085C-7E02

 Directory of C:\Documents and Settings\you\mystuff

04.05.2010  23:32    <DIR>          .
04.05.2010  23:32    <DIR>          ..
04.05.2010  23:32                 6 test.txt
               1 File(s)              6 bytes
               2 Dir(s)  14 804 623 360 bytes free

>
```

Sigue siendo correcto si ves información diferente a la mía, pero la tuya debería ser similar.

## linux

Linux es un sistema operativo variado con muchas formas diferentes de instalar software. Supongo que si estás ejecutando Linux entonces sabes cómo instalar paquetes, así que aquí tienes las instrucciones:

1. Usa su administrador de paquetes de Linux e instale el editor de texto [Atom](https://atom.io).
2. Asegúrate de poder acceder fácilmente a `Atom` colocándolo en el menú de su administrador de ventanas.
3. Encuentre tu programa `Terminal`. Podría llamarse `GNOME Terminal`, `Konsole` o `xterm`.
4. Coloca también su `Terminal` en su base.
5. Ejecuta tu programa `Terminal`. No parecerá gran cosa.
6. En tu programa `Terminal`, ejecuta `ruby -v`. Ejecutas cosas en `Terminal` simplemente escribiendo el nombre y presionando `Enter`.
   1. Si ejecuta `ruby -v` y no está allí, instálelo. *Asegúrate de instalar Ruby 2.1 o 2.0, no Ruby 1.9 o 1.8*
7. Escribe `quit()` y presione `Enter` para salir de Ruby.
8. Debería volver a aparecer un mensaje similar al que tenía antes de escribir `ruby -v`. Si no, descubre por qué.
9. Aprenda a crear un directorio en `Terminal`.
10. Aprenda cómo cambiar a un directorio en `Terminal`.
11. Usa tu editor para crear un archivo en este directorio. Normalmente creará el archivo `Save` o `Save As...` y seleccionará este directorio.
12. Regrese a la Terminal usando solo el teclado para cambiar de ventana. Búscalo si no puedes resolverlo.
13. De vuelta en `Terminal`, enumere el directorio para ver el archivo recién creado.

### Linux: lo que deberías ver

```console
$ ruby -v
ruby 2.1.2p95 (2014-05-08 revision 45877)
$ mkdir mystuff
$ cd mystuff
# ... Use Atom here to edit test.txt ...
$ ls
test.txt
$
```

Sigue siendo correcto si ves información diferente a la mía, pero la tuya debería ser similar.

## Ejecución del Ruby Shell interactivo `irb`

Periódicamente en el libro te diré que ejecutes `irb` o "ruby shell" para hacer algunos cálculos. Para ejecutar `irb` simplemente escriba `irb` en su Terminal y presione Enter como lo haría con cualquier otro comando. Una vez que se ejecuta `irb`, puede escribir código Ruby y ver los resultados inmediatamente. Para salir de `irb` simplemente escriba `quit`.

## Encontrar cosas en Internet

Una parte importante de este libro es aprender a investigar temas de programación en línea. Te diré que "busques esto en Internet" y tu trabajo es utilizar un motor de búsqueda para encontrar la respuesta. La razón por la que te hago buscar en lugar de simplemente darte la respuesta es porque quiero que seas un estudiante independiente que no necesite mi libro cuando termines con él. Si puedes encontrar las respuestas a tus preguntas en línea, entonces estás un paso más cerca de no necesitarme, y ese es mi objetivo.

Gracias a motores de búsqueda como Google puedes encontrar fácilmente cualquier cosa que te diga que busques. Si digo "buscar en línea las funciones de la array Ruby", simplemente haga esto:

1. Vaya a [http://google.com/](http://google.com/)
2. Tipo: `ruby array functions`
3. Lee los sitios web enumerados para encontrar la mejor respuesta.

Aquí hay una captura de pantalla mía haciendo esta búsqueda:

![_static/ruby/search_ruby.png](/images/book/ruby/search_ruby.png)

## Advertencias para principiantes

Ya has terminado con este ejercicio. Este ejercicio puede resultarle difícil dependiendo de su familiaridad con tu computadora. Si le resulta difícil, tómese el tiempo para leer, estudiar y superarlo, porque hasta que pueda hacer estas cosas tan básicas le resultará difícil realizar gran parte de la programación.

Si alguien le dice que se detenga en un ejercicio específico de este libro o que se salte algunos, debe ignorar a esa persona. Cualquiera que intente ocultarle conocimientos, o peor aún, hacer que los obtenga de ellos en lugar de hacerlo mediante sus propios esfuerzos, está tratando de hacer que usted dependa de ellos para sus habilidades. No los escuches y haz los ejercicios de todos modos para que aprendas a educarte.

Si un programador le dice que use `vim` o `emacs`, simplemente diga "no". Estos editores son para cuando seas un mejor programador. Todo lo que necesitas ahora es un editor que te permita poner texto en un archivo. Usaremos Atom (de ahora en adelante llamado "el editor de texto" o "un editor de texto") porque es simple e igual en todas las computadoras. Los programadores profesionales utilizan estos editores de texto, por lo que son lo suficientemente buenos para empezar.

Un programador eventualmente le dirá que use macOS o Linux. Si al programador le gustan las fuentes y la tipografía, le indicará que consiga una computadora macOS. Si le gusta el control y tiene una barba enorme, le dirá (o ze si prefiere pronombres sin género de humanos con barba) que instale Linux. Nuevamente, usa cualquier computadora que tenga ahora y que funcione. Todo lo que necesitas es un editor, una Terminal y Ruby.

Un programador en macOS intentará hacerte usar Homebrew o Macports pero *no* deberías usarlos. Todo lo que necesitas es Ruby, Atom y Terminal. Homebrew y Macports sirven para instalar una gran cantidad de software de una manera que arruina tu computadora y requiere más habilidades para repararla que usted o su amigo programador. Evítelo y tu computadora se mantendrá sana mientras lee este libro.

Un programador de Ruby le dirá que utilice Ruby "idiomático". La palabra "idiomático" significa algo diferente para los programadores de Ruby que para todos los demás en el mundo. Para usted y para mí, "idiomático" significa "una frase confusa que sólo un hablante nativo conocería y que debe evitarse en un lenguaje bien escrito". Para un programador de Ruby, "idiomático" significa "de la manera más fácil que lo hacen las personas más naturales, a menos que sea un programador real". El código de este libro es idiomático, pero es sencillo porque eres un principiante. Cuando me dieron a elegir entre un modismo de Ruby y un código claro para principiantes, elegí código claro para principiantes. Deberías decirle a este programador de Ruby que es muy fácil hacer Ruby idiomático más adelante, cuando toda la bola de cera esté al frente y al centro.

Finalmente, esta configuración te ayuda a hacer tres cosas de manera muy confiable mientras trabajas en los ejercicios:

1. *Escribir* ejercicios usando el editor de texto Atom.
2. *Ejecuta* los ejercicios que escribiste.
3. *Arréglalos* cuando estén rotos.
4. Repite.

Cualquier otra cosa sólo te confundirá, así que sigue el plan.
