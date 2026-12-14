# Storing Posts in Array/Memory

## 1. Why Do We Need to Store Posts?

If we look at our `create_posts` path operation, we can see that we're not actually saving anything.

We're only receiving the data, printing it, and sending it back to the user.

That's not how a real application should work. We need to store posts so that we can retrieve and manage them later.

Ideally, we'd save these posts in a database so that the data persists. However, we're not quite ready to work with databases yet, so we'll keep things simple for now.

Instead, we'll store our posts **in memory**.

## 2. Creating a List to Store Posts

We'll create a variable called `my_posts` containing two entries:

```python
my_posts = [
    {
        "title": "title of post 1",
        "content": "content of post 1",
        "id": 1
    },
    {
        "title": "favorite foods",
        "content": "I like pizza",
        "id": 2
    }
]
```

Here:

- `my_posts` is a Python list.
- Each entry inside the list is a dictionary.
- Each dictionary represents a post.
- Every post has a title, content, and ID.

## 3. Retrieving Posts

Now we'll update our GET path operation:

```python
@app.get("/posts")
def get_posts():
    return {"data": my_posts}
```

Instead of returning a hardcoded response, we're now returning our `my_posts` list.

FastAPI automatically serializes the Python data into JSON, allowing us to send it back to the client as an API response.

## 4. Testing with Postman

Let's send a GET request to:

```text
http://127.0.0.1:8000/posts
```

We receive the following response:

```json
{
    "data": [
        {
            "title": "title of post 1",
            "content": "content of post 1",
            "id": 1
        },
        {
            "title": "favorite foods",
            "content": "I like pizza",
            "id": 2
        }
    ]
}
```

Great! We can now retrieve both posts through our API.

## 5. Important Note

We're currently storing posts in memory, not in a database.

This means that if we restart our FastAPI server, any posts added during runtime will be lost, and the original list will be loaded again.

A database will eventually solve this problem by allowing us to persist data.

## Next Step

We'll update the `create_posts` path operation so that we can figure out how to add new posts to our `my_posts` list.