# Python Type Casting: int, float, str | Python for AI · Lesson 4

type() and len(), then type casting with int(), float(), bool() and str(): from int, from float (int() cuts, round() rounds), and from text (only number text can become a number).

## Notes (boards from the video)

Open `notes/notes.excalidraw` in VS Code (Excalidraw extension) or on [excalidraw.com](https://excalidraw.com), or view the pictures:

1. [Intro](notes/01_intro.png)
2. [type() and len()](notes/02_types.png)
3. [Casting from int](notes/03_from_int.png)
4. [Casting from float](notes/04_from_float.png)
5. [Casting from str](notes/05_from_str.png)
6. [Why casting matters in AI](notes/06_in_ai.png)
7. [Recap](notes/07_recap.png)
8. [Practice](notes/08_practice.png)

## Code

Every line is commented. Run a file from this folder:

```bash
python3 01_type_len.py       # Windows: python 01_type_len.py
```

| File | Topics |
|---|---|
| `01_type_len.py` | type() and len(), Error: len of a number |
| `02_from_int.py` | int to float, bool, str, Error: number + text |
| `03_from_float.py` | float to int, bool, str |
| `04_from_str.py` | Number text, Error: decimal text to int, bool of text |

## Practice

Create bill.py: qty = "42" and price = "199.50" (both text). Cast them and print the total. Then guess, and print, bool(""), bool("A"), bool(0) and bool(3).

```
Total value: 8379.0
False True False True
```

One possible solution: [practice/bill.py](practice/bill.py).

**Next:** Lesson 5: input()
