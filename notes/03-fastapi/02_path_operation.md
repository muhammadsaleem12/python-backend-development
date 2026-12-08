# Path Operation in FastAPI

A **path operation** connects an HTTP request to a Python function. It tells FastAPI what to do when a client accesses a particular URL using a specific HTTP method.

```python
@app.get("/")
def get_user():
    return {"message": "Welcome to my API."}
```

## Understanding Each Line

**1. `@app.get("/")`**

- `@` is used to apply a decorator.
- `app` is our FastAPI application instance.
- `.get()` defines an HTTP GET operation, commonly used to retrieve data.
- `"/"` is the path (URL route) where this operation is available. Here, it is the root path.

**2. `def get_user():`**

- `def` defines a Python function.
- `get_user` is the function's name.
- This function runs when a client sends a GET request to `/`.

**3. `return {"message": "Welcome to my API."}`**

- `return` sends the result back from the function.
- The dictionary is automatically converted into a JSON response by FastAPI.

## In Simple Words

When someone sends a **GET request** to the root URL `/`, FastAPI calls `get_user()` and returns:

```json
{
    "message": "Welcome to my API."
}
```

**Remember:** The decorator defines *when and where* the function should run, while the function defines *what it should do*.

**Key concept:** A path operation consists of an HTTP method, a URL path, and the function that handles the request.


# ADDED NEW PATH OPERATOR.
I just added a new path operator, this time i wanted to retrieve the data, lets say my posts, so i created a function called:

**def get_posts**

and ofcourse above that line i defined the decorator:

**@app.get(/posts)**

but this time i changed the path to /posts this way if i type:

**http://127.0.0.1:8000/posts**

in the browser ill be able to see the data that the fucntion actually returned which is:

return {"data": "This is your post"}



## ORDER OF PATH OPERATIONS

In FastAPI, the order in which path operations are defined can matter.

```python
@app.get("/")
def get_user():
    return {"message": "Welcome to my API."}


@app.get("/posts")
def get_posts():
    return {"data": "This is your post"}
```

FastAPI checks incoming requests against the registered routes.

- `@app.get("/")` handles GET requests to the root path.
- `@app.get("/posts")` handles GET requests to `/posts`.

**Why does order matter?**

FastAPI checks routes in the order they are registered. If two routes could match the same request, the first matching route is used.

For example, a general route like `/posts/{post_id}` placed before a specific route like `/posts/latest` could match `"latest"` as the `post_id`, preventing the specific route from being reached.

**Remember:** Put specific routes before general, overlapping routes to avoid unexpected matches.
