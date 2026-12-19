# Deleting Posts

In this section, we implemented the **DELETE** operation to remove a post using its ID.

## 1. Finding the post index

First, we created a helper function called `find_index_post()` below our existing `find_post()` function.

```python
def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p["id"] == id:
            return i
```

**How it works:**

- `enumerate(my_posts)` gives us both the index and the post.
- We check whether the post's ID matches the requested ID.
- If it matches, we return its index.
- If no match is found, the function returns `None`.

We need the index because Python's `pop()` method removes an item from a list using its index.

## 2. Creating the DELETE path operation

Next, we added a new path operation:

```python
@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    index = find_index_post(id)

    if index == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with the id: {id} does not exist"
        )

    my_posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
```

### How it works

1. **Receive the ID:** The API gets the post ID from the URL.
2. **Find its index:** `find_index_post(id)` searches for the post and returns its index.
3. **Check existence:** If the index is `None`, the post doesn't exist, so we raise an `HTTPException` with a `404 Not Found` status.
4. **Delete the post:** `my_posts.pop(index)` removes the matching post from our list.
5. **Return the response:** We return `204 No Content` because the deletion was successful and there is no response body to send.

## 3. Testing with Postman

Send a DELETE request:

```text
DELETE http://127.0.0.1:8000/posts/1
```

Expected results:

| Situation           | Status code    | Result                                              |
| ------------------- | -------------- | --------------------------------------------------- |
| Post exists         | 204 No Content | Post is deleted; response body is empty.            |
| Post does not exist | 404 Not Found  | Error message explains that the post was not found. |

If we try deleting the same ID again, the API returns `404 Not Found` because that post has already been removed.

## Important Takeaways

- `enumerate()` lets us access both an item's index and its value.
- `pop(index)` removes an item from a Python list.
- `HTTPException` handles cases where the requested post does not exist.
- `204 No Content` indicates successful deletion without returning a response body.
- `404 Not Found` indicates that the requested resource could not be found.

**Next:** Updating posts using the PUT/PATCH methods.

**Note:** Ofcourse, there are other ways that may prove to be better and more professional, however this is how we handle the deletion for now and we'll implement the best practices in the coming days once we start working with a database.