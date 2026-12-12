# Pydantic Schemas & Data Validation

## 1. Why Do We Need Schemas?

When receiving data from a client, there are a few problems we need to consider:

- It's inconvenient to manually extract every value from the request body.
- The client can send whatever data they want.
- The received data isn't automatically validated when using a plain dictionary.
- We ultimately want to ensure that clients send data in the exact structure and format we expect.

To solve these problems, we'll use a library called **Pydantic**.

Pydantic allows us to define the structure and data types we expect.

**Note:** Pydantic is an independent Python library. It isn't part of FastAPI and can be used in other Python projects as well. FastAPI simply integrates with Pydantic to make defining and validating schemas easier.

## 2. Creating Our First Pydantic Schema

### Step 1: Import BaseModel

```python
from pydantic import BaseModel
```

`BaseModel` is the foundation for creating Pydantic models.

### Step 2: Create a Post Class

For now, we want to receive two things from the client:

- A title
- Content

We define our schema like this:

```python
class Post(BaseModel):
    title: str
    content: str
```

Here:

- `Post` is our class name.
- `BaseModel` makes it a Pydantic model.
- `title: str` means the title must be a string.
- `content: str` means the content must also be a string.

This class defines the structure of the data we expect from the client.

## 3. Using Our Schema in the POST Path Operation

Previously, we used:

```python
payload: dict = Body(...)
```

Now, we'll replace it with our Pydantic model:

```python
post: Post
```

Our updated path operation:

```python
@app.post("/createposts")
def create_posts(post: Post):
    print(post)
    return {"data": post}
```

Now FastAPI automatically:

1. Receives the JSON data from the client.
2. Validates it against our `Post` schema.
3. Checks whether the required fields exist and have the expected data types.
4. Passes the validated data to our function.

If the data doesn't match our schema, FastAPI automatically returns a validation error.

### Example: Missing Title

If we remove the title from our Postman request and send only:

```json
{
    "content": "Check out these awesome beaches"
}
```

FastAPI returns:

```json
{
    "detail": [
        {
            "type": "missing",
            "loc": [
                "body",
                "title"
            ],
            "msg": "Field required",
            "input": {
                "content": "Check out these awesome beaches"
            }
        }
    ]
}
```

We didn't write any code to generate this error. FastAPI automatically handles the validation and informs us that the required `title` field is missing.

## 4. Adding Optional Fields

Next, I added two more fields to our `Post` schema.

### Published

```python
published: bool = True
```

This field has a default value of `True`.

If the client doesn't provide `published`, Pydantic automatically uses `True`.

If the client does provide it, the value must be a boolean.

### Rating

First, we import Optional:

```python
from typing import Optional
```

Then add:

```python
rating: Optional[int] = None
```

This means:

- The rating can be an integer.
- The client doesn't have to provide it.
- If it isn't provided, its default value will be `None`.
- If the client provides a value, it must be an integer or `None`.

For example, if the client sends `"hello"` instead of an integer:

```json
{
    "title": "Top beaches in florida",
    "content": "Check out these awesome beaches",
    "rating": "hello"
}
```

FastAPI returns a validation error:

```json
{
    "detail": [
        {
            "type": "int_parsing",
            "loc": [
                "body",
                "rating"
            ],
            "msg": "Input should be a valid integer, unable to parse string as an integer",
            "input": "hello"
        }
    ]
}
```

This ensures that the client sends the correct data types, even for optional fields.

## 5. Why Are Pydantic Schemas Useful?

By using Pydantic models, we can ensure that the data received from the frontend follows the structure we expect.

Instead of manually checking every field ourselves, Pydantic handles the validation for us.

In upcoming lessons, we'll also learn how Pydantic can validate the data our API sends back to the client, not just the data it receives.

## 6. Understanding model_dump()

One last useful thing I learned is:

```python
@app.post("/createposts")
def create_posts(post: Post):
    print(post)
    print(post.model_dump())
    return {"data": post}
```

Notice that we're printing `post` twice, but the second time we're using `.model_dump()`.

**What is the difference?**

- `print(post)` prints the Pydantic model itself, showing its fields and values.
- `print(post.model_dump())` converts the Pydantic model into a regular Python dictionary.

For example, the output of `.model_dump()` would look like:

```python
{
    'title': 'Top beaches in florida',
    'content': 'Check out these awesome beaches',
    'published': True,
    'rating': None
}
```

### Why Do We Need model_dump()?

Sometimes we need to work with the received data as a normal Python dictionary rather than a Pydantic model.

For example, we might want to:

- Access and manipulate the data.
- Pass it to another function that expects a dictionary.
- Prepare it for database operations.

`.model_dump()` makes this conversion easy.

**Important:** `.model_dump()` does not validate the data again. Validation already happened when FastAPI created the Pydantic model.

Also, `return {"data": post}` works because FastAPI can automatically serialize a Pydantic model into JSON for the API response.

**Remember:**
- `post` → The Pydantic model.
- `post.model_dump()` → The same data converted into a Python dictionary.
- `return {"data": post}` → FastAPI serializes the model into a JSON response.

---

**Key takeaway:** Pydantic schemas define the structure of the data we expect, validate incoming data, and help us work with that data safely and consistently.