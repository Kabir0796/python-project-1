# Student records in the terminal

**Python · 1 of 5**  ·  [All five projects](https://github.com/Kabir0796/Python-mini-project)  ·  [Source code](student_record_unit1.py)  ·  [Tests](test_cli.py)  ·  [Next](https://github.com/Kabir0796/python-project-2)

Enter a student's marks and attendance, then look up their average and letter grade by roll number. This first version keeps all records in memory.

## Run locally

Use Python 3 with the standard library. From the repository root, run the following commands. The original ZIP can stay closed.

```sh
python student_record_unit1.py
```

## Try it

1. Choose **1** and add a sample student with roll number `101`, semester `1` and attendance `90`.
2. Enter two subjects, Python with `85` and Maths with `95`.
3. Choose **4**, then **5**, entering `101` each time. The average is **90.00** and the grade is **A+**.

The program rejects duplicate roll numbers and asks again for marks outside 0–100. Choose **6** to exit. Records disappear when the program closes.

## Run the tests

```sh
python -m unittest -v
```

The tests run the menu in a temporary folder with fictional inputs. Tested with Python 3.12.
