# Updating Posts

In this section, we implemented the **UPDATE** operation using the HTTP `PUT` method.

Our goal is to update an existing post using its ID.

## 1. Creating the PUT path operation

We created a new path operation using our existing `Post` Pydantic schema:

```python
@app.put("/posts/{id}")
def update_post(id: int, post: Post):
    index = find_index_post(id)

    if index == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with the id: {id} does not exist"
        )

    post_dict = post.model_dump()
    post_dict['id'] = id
    my_posts[index] = post_dict

    return {"data": post_dict}
```

## 2. How it works

1. **Receive the ID and post data:** The function receives the post ID from the URL and the updated post data from the request body.
2. **Find the post:** `find_index_post(id)` searches for the existing post and returns its index.
3. **Check existence:** If the index is `None`, we raise an `HTTPException` with a `404 Not Found` status.
4. **Convert to dictionary:** `post.model_dump()` converts the validated Pydantic model into a Python dictionary.
5. **Preserve the ID:** We add the requested ID to the dictionary using `post_dict['id'] = id`.
6. **Replace the old post:** `my_posts[index] = post_dict` replaces the existing post at that index with the updated data.
7. **Return the result:** We return the updated post in the response.

We reuse `find_index_post()` and `Post` instead of creating new helper functions or schemas.

## 3. Testing with Postman

Send a PUT request:

```text
PUT http://127.0.0.1:8000/posts/1
```

Request body (Body → raw → JSON):

```json
{
    "title": "updated title",
    "content": "This is the new content"
}
```

The response:

```json
{
    "data": {
        "title": "updated title",
        "content": "This is the new content",
        "published": true,
        "rating": null,
        "id": 1
    }
}
```

The other fields are handled by the default values defined in our `Post` schema.

## 4. Verifying the update

We can send a GET request to retrieve all posts:

```text
GET http://127.0.0.1:8000/posts
```

The updated post now appears in the list with its new title and content.

## 5. Important: PUT vs PATCH

Our implementation uses `PUT`, which replaces the existing post with the submitted data.

This means:

- Required fields such as `title` and `content` must be provided.
- Fields with defaults, such as `published` and `rating`, receive their default values if omitted.
- If we only want to update the title, we still need to provide the required content field.

`PATCH` is generally used when we want to update only selected fields without replacing the entire resource.

## Important Takeaways

- `PUT` is used to replace an existing resource.
- We can reuse an existing Pydantic schema for update requests.
- `model_dump()` converts a Pydantic model into a dictionary.
- `find_index_post()` helps locate the post we want to replace.
- `HTTPException` returns `404 Not Found` when the requested post doesn't exist.

**CRUD operations are now complete!**

We have implemented:

| Operation | HTTP method | Purpose |
|---|---|---|
| Create | POST | Create a new post |
| Read | GET | Retrieve posts |
| Update | PUT | Replace an existing post |
| Delete | DELETE | Remove a post |

**Next:** Before moving to an actual database, we'll improve our code using some best practices.