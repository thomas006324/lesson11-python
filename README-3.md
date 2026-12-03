# Lesson 11 – Hello and Mario, from C to Python

Two CS50x 2026 programs I first wrote in C in Lesson 2, rewritten in Python for IT 145-5. Both pass check50 (`sentimental/hello` and `sentimental/mario/less`).

## Hello

| C (`hello.c`, Lesson 2: fixed greeting) | Python (`hello.py`: asks for a name) |
|---|---|
| <pre>// Prints "hello, world" to the terminal<br>#include &lt;stdio.h&gt;<br><br>int main(void)<br>{<br>    printf("hello, world\n");<br>}</pre> | <pre># Ask for the user's name and greet them<br>name = input("What's your name? ")<br>print(f"hello, {name}")</pre> |

## Mario (less comfortable)

| C (`mario.c`, 32 lines) | Python (`mario.py`, 25 lines) |
|---|---|
| <pre>#include &lt;cs50.h&gt;<br>#include &lt;stdio.h&gt;<br><br>int main(void)<br>{<br>    int height;<br>    do<br>    {<br>        height = get_int("Height: ");<br>    }<br>    while (height &lt; 1 \|\| height &gt; 8);<br><br>    for (int i = 1; i &lt;= height; i++)<br>    {<br>        for (int j = 0; j &lt; height - i; j++)<br>        {<br>            printf(" ");<br>        }<br>        for (int k = 0; k &lt; i; k++)<br>        {<br>            printf("#");<br>        }<br>        printf("\n");<br>    }<br>}</pre> | <pre>def main():<br>    height = get_height()<br>    for row in range(1, height + 1):<br>        print(" " * (height - row) + "#" * row)<br><br><br>def get_height():<br>    while True:<br>        try:<br>            height = int(input("Height: "))<br>            if 1 &lt;= height &lt;= 8:<br>                return height<br>        except ValueError:<br>            pass<br><br><br>if __name__ == "__main__":<br>    main()</pre> |

*(Comments removed in the tables to keep them side by side; the full commented files are in this repository.)*

## What changed

- **Two nested loops became one line.** Python's string multiplication (`" " * 3` is three spaces) builds each row at once.
- **No types, braces, semicolons, `#include` or `\n`.** Indentation marks the blocks and `print` adds the newline.
- **Bad input.** In C, `get_int` re-prompted on its own when given text. In Python, `int("cat")` raises a `ValueError`, so `try / except` catches it and asks again.

## Run it

```
python hello.py
python mario.py
```
