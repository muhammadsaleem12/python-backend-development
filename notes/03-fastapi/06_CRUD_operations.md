# CRUD Operations

## 1. What Is a CRUD-Based Application?

CRUD stands for:

- **C – Create**
- **R – Read**
- **U – Update**
- **D – Delete**

These are the four basic operations used to manage data in an application.

Since we're building a social media application, we'll need all four operations to manage posts.

## 2. Understanding CRUD Through Our API

Let's imagine how these operations will work:

### Create – POST

Used to create a new post.

```python
@app.post("/posts")
```

Example: A user creates a new social media post.

### Read – GET

Used to retrieve existing posts.

**Get all posts:**

```python
@app.get("/posts")
```

**Get a specific post:**

```python
@app.get("/posts/{id}")
```

Example: Retrieve all posts or get a particular post using its ID.

### Update – PUT / PATCH

Used to update an existing post.

```python
@app.put("/posts/{id}")
```

Or:

```python
@app.patch("/posts/{id}")
```

- **PUT:** Generally replaces the existing resource with the updated version.
- **PATCH:** Updates only specific fields without replacing the entire resource.

Example: A user edits the title or content of their post.

### Delete – DELETE

Used to remove an existing post.

```python
@app.delete("/posts/{id}")
```

Example: A user deletes one of their posts.

## 3. Quick Overview

| Operation | HTTP Method | Endpoint |
|---|---|---|
| Create | POST | `/posts` |
| Read all | GET | `/posts` |
| Read one | GET | `/posts/{id}` |
| Update | PUT / PATCH | `/posts/{id}` |
| Delete | DELETE | `/posts/{id}` |

**Note:** `{id}` represents a path parameter. For example, `/posts/5` refers to the post with ID 5.

## 4. Important Takeaway

These are common REST API conventions. They help keep API endpoints predictable and understandable.

As we continue building our Social Media API, we'll implement these operations while following proper practices for handling requests, validating data, and managing database records.

We'll also learn how to return appropriate HTTP status codes. For example:

- `201 Created` – A resource was successfully created.
- `200 OK` – A request was successful.
- `204 No Content` – A request succeeded without returning a response body.
- `404 Not Found` – The requested resource doesn't exist.