# Retrieve One Post

## 1. Retrieving a Specific Post

So far, we've learned how to retrieve all posts. But what if we only want to retrieve one particular post using its ID?

For that, we create another path operation:

```python
@app.get("/posts/{id}")
def get_post(id: int):
    post = find_post(id)
    return {"post_detail": post}
```

Here:

- `@app.get("/posts/{id}")` defines a GET path that accepts a post ID.
- `{id}` is a path parameter that allows us to request a specific post.
- `id: int` tells FastAPI that the ID must be an integer.
- `find_post(id)` searches our `my_posts` list for the matching post.
- `post` stores the result returned by `find_post()`.
- Finally, we return the post to the client.

## 2. Understanding the find_post() Function

For our path operation to work, we need another function to search through our posts.

We'll define it just below our `my_posts` list:

```python
def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p
```

Let's understand what's happening:

- `def find_post(id):` defines a function that receives the ID we're looking for.
- `for p in my_posts:` loops through every post in our list.
- `if p["id"] == id:` checks whether the current post's ID matches the ID we're searching for.
- `return p` returns the post if a matching ID is found.

If no matching ID is found, the function currently returns `None`.

## 3. How Do Both Functions Work Together?

Let's imagine we send this GET request through Postman:

```text
http://127.0.0.1:8000/posts/2
```

Here's what happens:

1. FastAPI receives the request and extracts `2` from the URL.
2. FastAPI validates and converts the ID into an integer.
3. It calls `get_post(2)`.
4. Inside that function, `find_post(2)` is called.
5. `find_post()` searches through our `my_posts` list.
6. When it finds a post with ID `2`, it returns that post.
7. The result is sent back to the client.

### Successful Response

When I tested:

```text
GET http://127.0.0.1:8000/posts/2
```

I received:

```json
{
    "post_detail": {
        "title": "favorite foods",
        "content": "I like pizza",
        "id": 2
    }
}
```

Great! We successfully retrieved one specific post using its ID.

## 4. Why Do We Use id: int?

An interesting thing about URL parameters is that they arrive as strings by default.

For example:

```text
/posts/2
```

The `2` comes from the URL as a string.

However, our stored post IDs are integers:

```python
{"title": "favorite foods", "content": "I like pizza", "id": 2}
```

If we compare a string `"2"` with an integer `2`, they won't match.

That's why we define:

```python
def get_post(id: int):
```

This tells FastAPI to validate the incoming ID as an integer and convert a valid integer string into an actual integer before passing it to our function.

We don't need to manually use `int()` because FastAPI handles this for us.

### Testing an Invalid ID

I also tested:

```text
GET http://127.0.0.1:8000/posts/ajsfghj
```

Since `"ajsfghj"` cannot be converted into an integer, FastAPI automatically returned a validation error:

```json
{
    "detail": [
        {
            "type": "int_parsing",
            "loc": [
                "path",
                "id"
            ],
            "msg": "Input should be a valid integer, unable to parse string as an integer",
            "input": "ajsfghj"
        }
    ]
}
```

Notice that the error tells us:

- `type`: The error is related to integer parsing.
- `loc`: The error occurred in the URL path parameter named `id`.
- `msg`: The value couldn't be converted into an integer.
- `input`: The invalid value we provided.

We didn't write any code to generate this error. FastAPI automatically validates the parameter and returns the error.

## 5. Is find_post() the Best Practice?

Our current `find_post()` function works perfectly fine for learning purposes.

However, it has some limitations:

- It searches through the list one post at a time.
- Searching can become slower as the number of posts increases.
- If no post is found, it returns `None`, but our current path operation doesn't properly handle that situation.

For now, this is a simple way to understand how searching works.

Later, when we start working with databases, we'll use more appropriate methods to retrieve records efficiently and handle missing posts properly.

---

**Key takeaway:** FastAPI extracts and validates the ID from the URL, `get_post()` calls `find_post()`, and `find_post()` searches our list and returns the matching post.