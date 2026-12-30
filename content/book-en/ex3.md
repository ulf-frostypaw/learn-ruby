---
title: "Exercise 3: Numbers and Math"
source: "http://learnrubythehardway.org/book/ex3.html"
order: 6
---

# Exercise 3: Numbers and Math

Every programming language has some kind of way of doing numbers and math. Do not worry: programmers frequently lie about being math geniuses when they really aren't. If they were math geniuses, they would be doing math, not writing buggy web frameworks so they can drive race cars.

This exercise has lots of math symbols. Let's name them right away so you know what they are called. As you type this one in, say the name. When saying them feels boring you can stop saying them. Here are the names:

- `+` plus
- `-` minus
- `/` slash
- `*` asterisk
- `%` percent
- `<` less-than
- `>` greater-than
- `<=` less-than-equal
- `>=` greater-than-equal

Notice how the operations are missing? After you type in the code for this exercise, go back and figure out what each of these does and complete the table. For example, `+` does addition.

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

Make sure you type this exactly before you run it. Compare each line of your file to my file.

> **Note**
>
> The use of `#{3+2}` in the code above is how you insert Ruby computations into text strings. You can put anything that is Ruby code between the `{` (left-bracket) and `}` (right-bracket) characters and Ruby will run it and put the result there instead of those characters. It may not make a lot of sense right now, but you will use this more and more in the book and begin to understand it as you work.

## What You Should See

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

## Study Drills

1. Above each line, use the `#` to write a comment to yourself explaining what the line does.
2. Remember in Exercise 0 when you started `irb`? Start `irb` this way again and, using the math operators, use Ruby as a calculator.
3. Find something you need to calculate and write a new `.rb` file that does it.
4. Rewrite `ex3.rb` to use floating point numbers so it's more accurate. 20.0 is floating point.

## Common Student Questions

**Why is the `%` character a "modulus" and not a "percent"?**

Mostly that's just how the designers chose to use that symbol. In normal writing you are correct to read it as a "percent." In programming this calculation is typically done with simple division and the `/` operator. The `%` modulus is a different operation that just happens to use the `%` symbol.

**How does `%` work?**

Another way to say it is, "X divided by Y with J remaining." For example, "100 divided by 16 with 4 remaining." The result of `%` is the J part, or the remaining part.

**What is the order of operations?**

In the United States we use an acronym called PEMDAS which stands for Parentheses Exponents Multiplication Division Addition Subtraction. That's the order Ruby follows as well. The mistake people make with `PEMDAS` is to think this is a strict order, as in "Do P, then E, then M, then D, then A, then S." The actual order is you do the multiplication *and* division (M&D) in one step, from left to right, *then* you do the addition and subtraction in one step from left to right. So, you could rewrite `PEMDAS` as `PE(M&D)(A&S)`.
