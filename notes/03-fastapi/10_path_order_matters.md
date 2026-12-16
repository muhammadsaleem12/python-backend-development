# Why Path Operation Order Matters

## 1. The Problem

Consider these two path operations:

```python
@app.get("/posts/{id}")
def get_post(id: int):
    post = find_post(id)
    return {"post_detail": post}


@app.get("/posts/latest")
def get_latest_post():
    post = my_posts[len(my_posts)-1]
    return {"detail": post}
```

Now, if we send a GET request to:

```text
http://127.0.0.1:8000/posts/latest
```

We get an error because FastAPI encounters `/posts/{id}` first.

It treats `"latest"` as the value of `{id}` and tries to convert it into an integer.

Since `"latest"` isn't an integer, validation fails.

## 2. The Solution

We simply move the more specific path operation above the general one:

```python
@app.get("/posts/latest")
def get_latest_post():
    post = my_posts[len(my_posts)-1]
    return {"detail": post}


@app.get("/posts/{id}")
def get_post(id: int):
    post = find_post(id)
    return {"post_detail": post}
```

Now FastAPI encounters `/posts/latest` first and correctly executes `get_latest_post()`.

## 3. Key Takeaway

FastAPI checks path operations in the order they are registered.

If two routes could match the same URL, the first matching route takes priority.

**Remember:** Always place specific routes before general routes that use path parameters to avoid unexpected matches.