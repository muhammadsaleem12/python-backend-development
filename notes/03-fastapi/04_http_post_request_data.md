# GET vs POST & Creating a POST Path Operation

## 1. Difference Between GET and POST

Both GET and POST are HTTP methods used to communicate with an API.

- **GET:** Used to request or retrieve data from an API.
- **POST:** Used to send data to an API, commonly to create something new.

**Simple example:**

- GET `/posts` → Ask the API to show us the posts.
- POST `/createposts` → Send data to the API to create a post.

## 2. Creating a POST Path Operation

Here is the code:

```python
from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/createposts")
def create_posts(payload: dict = Body(...)):
    print(payload)
    return {"new_post": f"title: {payload['title']} content: {payload['content']}"}
```

### Understanding the Code

**`@app.post("/createposts")`**

Defines a POST path operation. When a client sends a POST request to `/createposts`, FastAPI calls the function below it.

**`def create_posts(payload: dict = Body(...)):`**

- `def create_posts()` defines the function that handles the request.
- `payload` is the variable that receives the data sent by the client.
- `dict` tells Python to expect a dictionary.
- `Body(...)` tells FastAPI to read the data from the request body.
- `...` means the request body is required.

**`print(payload)`**

Prints the received data in the terminal, allowing us to see what the client sent.

**`return {...}`**

Returns a response containing the title and content received from the client.

We access individual values using dictionary keys:

- `payload['title']`
- `payload['content']`

## 3. Sending Data Through Postman

To test our POST operation:

1. Open Postman and create a request.
2. Select the **POST** method.
3. Enter the URL:

```text
http://127.0.0.1:8000/createposts
```

4. Open the **Body** tab.
5. Select **raw**.
6. Choose **JSON** from the format dropdown.
7. Enter the following data:

```json
{
    "title": "Top beaches in florida",
    "content": "Check out these awesome beaches"
}
```

8. Click **Send**.

## 4. What Happens Behind the Scenes?

1. Postman sends a POST request containing our JSON data.
2. FastAPI receives the request.
3. `Body(...)` reads the JSON data and places it into the `payload` variable as a Python dictionary.
4. `print(payload)` displays the dictionary in our terminal.
5. The function accesses the title and content and returns a response.

### Expected API Response

```json
{
    "new_post": "title: Top beaches in florida content: Check out these awesome beaches"
}
```

## Key Takeaway

GET retrieves data, while POST sends data to the API.

With FastAPI, we can receive JSON data through the request body, access it inside a Python function, process it, and return a response.

**Note:** Our current example only receives and returns the post data. It does not permanently save the post in a database yet.