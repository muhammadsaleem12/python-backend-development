# Changing Response Status Codes

When a post ID does not exist, our API initially returned a `200 OK` status with:

```json
{
    "post_detail": null
}
```

This is misleading because the requested post was not found. We should return **404 Not Found** instead.

## 1. Using the Response object

We can manually change the response status code by importing `Response` and `status`:

```python
from fastapi import Response, status
```

Then update the path operation:

```python
@app.get("/posts/{id}")
def get_post(id: int, response: Response):
    post = find_post(id)

    if not post:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"message": f"Post with id: {id} was not found"}

    return {"post_detail": post}
```

This works, but FastAPI provides a cleaner way.

## 2. Using HTTPException

Instead of manually changing the response status code, we can raise FastAPI's built-in `HTTPException`.

Import it:

```python
from fastapi import HTTPException
```

Update the function:

```python
@app.get("/posts/{id}")
def get_post(id: int):
    post = find_post(id)

    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id: {id} was not found"
        )

    return {"post_detail": post}
```

**Why is this better?**

- `HTTPException` automatically stops the normal execution of the function.
- It returns the specified HTTP status code.
- It provides an error response with a descriptive message.
- We no longer need the `Response` parameter or a separate return statement for the error.

Example response when post ID 5 does not exist:

```json
{
    "detail": "Post with id: 5 was not found"
}
```

## 3. Setting a status code when creating a post

When a new post is successfully created, the appropriate status code is **201 Created**, rather than the default `200 OK`.

We can set it directly in the route decorator:

```python
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_posts(post: Post):
    # Create post logic
    ...
```

## Important Takeaways

| Status code | Meaning | Example |
|---|---|---|
| 200 OK | Request successful | Retrieving posts |
| 201 Created | A resource was created | Creating a post |
| 404 Not Found | Requested resource does not exist | Post ID not found |

**Remember:**
- Use `status.HTTP_...` constants instead of hardcoding status numbers.
- Use `HTTPException` when a request should result in an HTTP error.
- Use `status_code` in a route decorator to set the normal success response code.

`HTTPException` is useful whenever we need to stop a request and return an appropriate error to the client.