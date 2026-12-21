# Automatic API Documentation

FastAPI comes with built-in support for **automatic API documentation**.

Normally, developers have to write and maintain API documentation manually. FastAPI makes this easier by generating documentation automatically from our existing path operations, parameters, and Pydantic schemas.

The best part is that we don't need to write additional code to enable it.

## 1. Swagger UI (`/docs`)

To access the interactive documentation, open:

```text
http://127.0.0.1:8000/docs
```

FastAPI uses **Swagger UI** to display our API endpoints in a clean, interactive interface.

It automatically lists our available path operations, such as:

| HTTP method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Get User |
| GET | `/posts` | Get Posts |
| POST | `/posts` | Create Posts |
| GET | `/posts/{id}` | Get Post |
| DELETE | `/posts/{id}` | Delete Post |
| PUT | `/posts/{id}` | Update Post |

### Trying out API endpoints

Swagger UI is not just for viewing documentation. We can also test our API directly from the browser.

1. Open an endpoint.
2. Click **Try it out**.
3. Enter any required parameters or request body.
4. Click **Execute**.
5. View the response, status code, and other details.

This allows us to test our GET, POST, PUT, and DELETE operations without opening Postman.

## 2. ReDoc (`/redoc`)

FastAPI also provides another documentation interface called **ReDoc**.

To access it, open:

```text
http://127.0.0.1:8000/redoc
```

ReDoc presents the API documentation in a different visual layout.

It serves the same general purpose as Swagger UI, but its appearance and organization are different. Unlike Swagger UI, ReDoc is primarily a documentation-reading interface rather than an interactive API testing tool.

## 3. Important Takeaways

- FastAPI automatically generates API documentation.
- We don't need to manually document every endpoint.
- Documentation is generated from our existing routes, parameters, and schemas.
- Swagger UI is available at `/docs` and allows us to interact with our API.
- ReDoc is available at `/redoc` and provides an alternative documentation layout.
- As our API changes, its generated documentation updates automatically.

**Remember:** Automatic documentation makes API development and testing easier while helping keep documentation in sync with our actual API.