# Python input() Explained + Mini AI App | Python for AI · Lesson 5

input() always gives text, so we cast it (int, float). Nested casting, joining and repeating text with + and *, why not eval(), and a mini AI app that turns a question into a prompt.

## Notes (boards from the video)

Open `notes/notes.excalidraw` in VS Code (Excalidraw extension) or on [excalidraw.com](https://excalidraw.com), or view the pictures:

1. [Intro](notes/01_intro.png)
2. [input(): always text](notes/02_input.png)
3. [Casting the input](notes/03_cast.png)
4. [Text + text · text * number](notes/04_join.png)
5. [A mini AI app](notes/05_chat.png)
6. [Recap](notes/06_recap.png)
7. [Practice](notes/07_practice.png)

## Code

Every line is commented. Run a file from this folder:

```bash
python3 01_input.py       # Windows: python 01_input.py
```

| File | Topics |
|---|---|
| `01_input.py` | input() gives text, Error: text + number |
| `02_cast_input.py` | int(input()), Error: decimal into int, Print the salary |
| `03_nested.py` | Nested casting |
| `04_join.py` | Join and repeat, Error: text + number |
| `05_chat.py` | Question to prompt |

## Practice

Create service.py: ask "How old were you on your start date?" and "How old are you today?", then print "Congratulations on N years of service!" using +.

```
How old were you on your start date? 25
How old are you today? 31
Congratulations on 6 years of service!
```

One possible solution: [practice/service.py](practice/service.py).

**Next:** Lesson 6: Strings: indexing and slicing
