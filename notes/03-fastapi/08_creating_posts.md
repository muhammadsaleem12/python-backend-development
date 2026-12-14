# Creating Posts

## 1. Updating Our create_posts Function

In this lesson, we're updating our `create_posts` function so that we can actually save new posts in our `my_posts` list.

Previously, we could receive and return data, but we weren't storing it.

Here's our updated code:

```python
from random import randrange

@app.post("/posts")
def create_posts(post: Post):
    post_dict = post.model_dump()
    post_dict['id'] = randrange(0, 1000000)
    my_posts.append(post_dict)
    return {"data": post_dict}
```

## 2. Understanding the Changes

Let's understand what's happening here.

**Step 1: Convert the Pydantic model into a dictionary**

```python
post_dict = post.model_dump()
```

We use `.model_dump()` to convert our Pydantic model into a regular Python dictionary.

This makes it easier to add new information, such as an ID.

**Step 2: Generate a random ID**

```python
post_dict['id'] = randrange(0, 1000000)
```

We need a unique ID for every post.

Usually, databases handle ID generation for us. However, since we're not using a database yet, we'll generate a random number ourselves.

For this, we import:

```python
from random import randrange
```

`randrange(0, 1000000)` generates a random integer between 0 and 999999.

We then add that ID to our `post_dict`.

**Step 3: Add the post to our list**

```python
my_posts.append(post_dict)
```

The `.append()` method adds the newly created post to the end of our `my_posts` list.

Now our post is stored in memory.

**Step 4: Return the newly created post**

```python
return {"data": post_dict}
```

Finally, we return the post we just created, including its generated ID.

## 3. Testing Through Postman

Now let's create a new post.

Send a POST request to:

```text
http://127.0.0.1:8000/posts
```

With this JSON body:

```json
{
    "title": "Top Bay Areas in California",
    "content": "Here are some of the most famous bays in California",
    "rating": 5
}
```

We receive a successful response:

```json
{
    "data": {
        "title": "Top Bay Areas in California",
        "content": "Here are some of the most famous bays in California",
        "published": true,
        "rating": 5,
        "id": 66092
    }
}
```

Notice that:

- The title and content are the values we provided.
- `published` automatically defaults to `true` because we didn't provide it.
- The rating is set to `5`.
- An ID is generated automatically by our code.

## 4. Retrieving All Our Posts

Now let's check whether our new post was actually saved.

Send a GET request to:

```text
http://127.0.0.1:8000/posts
```

We receive all our stored posts:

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
        },
        {
            "title": "Top beaches in florida",
            "content": "Check out these awesome beaches",
            "published": true,
            "rating": 5,
            "id": 670495
        },
        {
            "title": "Top beaches in florida",
            "content": "Check out these awesome beaches",
            "published": true,
            "rating": 5,
            "id": 996648
        },
        {
            "title": "Top Bay Areas in California",
            "content": "Here are some of the most famous bays in California",
            "published": true,
            "rating": 5,
            "id": 66092
        }
    ]
}
```

Great! We can now see all five posts, including the one we just created.

This confirms that our POST operation successfully added the new post to our `my_posts` list.

## 5. Important Note

Our current ID generation method is only for practice.

Random IDs are not guaranteed to be unique. Two posts could theoretically receive the same ID.

When we start working with databases, we'll learn how databases can generate IDs and manage records more reliably.

Also, remember that our posts are still stored in memory, so restarting the server will reset the list.

**Key takeaway:** We've now connected our POST and GET operations. We can create posts, store them in memory, and retrieve them through our API. 