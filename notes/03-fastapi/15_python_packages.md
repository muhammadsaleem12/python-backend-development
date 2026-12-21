# Python Packages and `__init__.py`

Python provides a way to organize code into **modules and packages**. This becomes especially useful as our projects grow and we start separating code into multiple files.

## 1. Modules vs Packages

- **Module:** A single Python file, such as `main.py` or `database.py`.
- **Package:** A directory that groups related Python modules together.

For example:

```text
app/
    __init__.py
    main.py
```

Here:

- `app` is our package.
- `main.py` is a Python module inside that package.
- `__init__.py` marks the directory as a regular Python package.

## 2. What is `__init__.py`?

`__init__.py` is a special Python file commonly placed inside a package directory.

Its main purpose is to tell Python that the directory should be treated as a regular package.

It can also contain package initialization code or expose selected objects for easier imports, although we don't need to put anything inside it for now.

## 3. Why is it useful?

As our FastAPI project grows, we will have more files, such as:

```text
app/
    __init__.py
    main.py
    database.py
    models.py
    schemas.py
```

We can then import code from other modules using the package name:

```python
from app import database
```

Or import something specific:

```python
from app.database import get_db
```

This helps keep our project organized instead of putting everything inside `main.py`.

## 4. Is `__init__.py` mandatory?

Not always.

Modern Python supports namespace packages, which can work without an `__init__.py` file.

However, including it is still a common practice when creating regular Python packages because it makes the package structure explicit and predictable.

## Important Takeaways

- A module is a Python file.
- A package is a directory that groups Python modules.
- `__init__.py` marks a directory as a regular Python package.
- It can be empty; we don't need to write anything inside it right now.
- Packages make it easier to organize and import code as our application grows.

**Remember:** We are preparing our FastAPI project for a cleaner structure as we move beyond keeping everything in `main.py`.