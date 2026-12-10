# Working with Postman

## What Is Postman?

Postman is a tool used to send requests to APIs and inspect their responses.

It helps developers **test, debug, and work with APIs** without needing to build a frontend application.

## Our FastAPI Example

We have a simple FastAPI application:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_user():
    return {"message": "Welcome to my API."}

@app.get("/posts")
def get_posts():
    return {"data": "This is your post"}
```

Our development server is running at:

```text
http://127.0.0.1:8000
```

## Sending GET Requests with Postman

A GET request is used to retrieve data from an API.

In Postman:

1. Create a new HTTP request.
2. Select the **GET** method.
3. Enter the API URL.
4. Click **Send**.
5. Inspect the response returned by the server.

### Request 1: Root Path

```text
GET http://127.0.0.1:8000/
```

Response:

```json
{
    "message": "Welcome to my API."
}
```

### Request 2: Posts Path

```text
GET http://127.0.0.1:8000/posts
```

Response:

```json
{
    "data": "This is your post"
}
```

## Why Use Postman?

- **Test:** Check whether API endpoints work correctly.
- **Debug:** Inspect responses and identify problems.
- **Develop:** Test API functionality while building the backend.
- **Inspect:** View response data, status codes, and other details.

**Remember:** Postman acts as a client. It sends HTTP requests to our FastAPI server, and the server sends responses back.



**NOTES:** From now on I'm gonna be using postman to test out my API's through out this project. without using the browser.