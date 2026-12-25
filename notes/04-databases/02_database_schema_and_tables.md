# Database Schema and Tables

Now that PostgreSQL and pgAdmin 4 are installed, we're ready to understand how relational databases organize their data.

**pgAdmin 4** is a graphical user interface (GUI) for PostgreSQL. It allows us to manage databases, tables, queries, and other database objects without relying entirely on the command line.

Before configuring our database, let's understand some important concepts.

## 1. What is a Table?

A table represents a particular entity or subject in an application.

For example, an application might have these tables:

- Users
- Products
- Purchases

Each table stores information about its particular subject.

These tables can have relationships with one another. That's where the term **relational database** comes from.

For example, when a purchase happens:

- It must be associated with a user.
- It must contain information about the purchased product.

These relationships are generally established using foreign keys.

**In our social media application:**

We'll have posts and users. Each post should be associated with the user who created it.

Therefore, we'll need a relationship between our `users` and `posts` tables.

It's important to think about these relationships before designing a database.

## 2. Columns and Rows

Every table consists of columns and rows.

- **Columns:** Represent the attributes or properties of the data.
- **Rows:** Represent individual records or entries in the table.

For example, imagine our social media application has a `posts` table:

| id | title | content | published |
|---:|---|---|---|
| 1 | First Post | Hello everyone! | true |
| 2 | Favourite Foods | I love pizza. | true |
| 3 | Travel Plans | Visiting the mountains. | false |

Here:

- `id`, `title`, `content`, and `published` are columns.
- Each horizontal entry is a row.
- Each row represents one individual post.

## 3. PostgreSQL Data Types

Just like Python, PostgreSQL has different data types that determine what kind of information a column can store.

Some common examples:

| Category | PostgreSQL | Python |
|---|---|---|
| Numeric | INTEGER | int |
| Decimal | NUMERIC / DECIMAL | Decimal |
| Floating point | REAL / DOUBLE PRECISION | float |
| Text | VARCHAR / TEXT | str |
| Boolean | BOOLEAN | bool |
| Sequence | ARRAY | list |

**A small distinction:** PostgreSQL `ARRAY` is a database array type. It is not exactly the same as a Python list, although both can hold multiple values.

When creating a table, we choose appropriate data types for each column.

## 4. Primary Key

A **Primary Key** is a column, or combination of columns, that uniquely identifies each row in a table.

Every table can have only one primary key constraint, although that key can consist of multiple columns (a composite primary key).

For example:

| id (PRIMARY KEY) | title | content |
|---:|---|---|
| 1 | First Post | Hello everyone! |
| 2 | Favourite Foods | I love pizza. |
| 3 | Travel Plans | Visiting the mountains. |

Here, `id` is our primary key.

Its purpose is to make sure every record can be uniquely identified.

Important rules:

- Primary key values must be unique.
- A primary key cannot contain NULL values.
- Every row must have a primary key value.

### Does a Primary Key always have to be an ID?

No. A primary key doesn't necessarily have to be an `id` column.

We can choose any column that uniquely identifies each record.

For example, imagine a users table:

| email (PRIMARY KEY) | username |
|---|---|
| john@example.com | John |
| sara@example.com | Sara |
| mike@example.com | Mike |

Since each email address must be unique, we could technically use `email` as our primary key.

However, in real applications, using a separate ID as the primary key is often preferable because email addresses can change.

## 5. Unique Constraints

A **UNIQUE constraint** ensures that a column cannot contain duplicate non-NULL values.

Unlike a primary key, we can apply unique constraints to multiple columns in the same table.

For example, consider our users table:

| id (PRIMARY KEY) | username (UNIQUE) | email (UNIQUE) |
|---:|---|---|
| 1 | john | john@example.com |
| 2 | sara | sara@example.com |
| 3 | mike | mike@example.com |

Here:

- `id` uniquely identifies each user.
- `username` cannot be duplicated.
- `email` cannot be duplicated.

This prevents someone from registering with an already-used username or email address.

**Important:** PostgreSQL allows multiple NULL values in a UNIQUE column by default. A unique constraint doesn't automatically mean that a column must have a value.

## 6. NULL Constraints (NOT NULL)

In a database, `NULL` represents a missing or unknown value.

By default, a column can generally contain NULL values unless a constraint prevents it.

For example:

| id | username | email |
|---:|---|---|
| 1 | john | john@example.com |
| 2 | sara | NULL |
| 3 | mike | mike@example.com |

Here, Sara's email is missing.

But what if we require every user to provide an email address?

We can apply a **NOT NULL constraint** to the email column.

The table would then look like this:

| id | username | email |
|---:|---|---|
| 1 | john | john@example.com |
| 2 | sara | sara@example.com |
| 3 | mike | mike@example.com |

Now PostgreSQL will reject an attempt to insert a record without an email value.

**Remember:** NULL is not the same as an empty string (`""`). An empty string is still a value, whereas NULL represents the absence of a value.

## Important Takeaways

| Concept | Purpose |
|---|---|
| Table | Organizes related data |
| Column | Represents an attribute |
| Row | Represents an individual record |
| Data Type | Defines what kind of data a column stores |
| Primary Key | Uniquely identifies each row |
| UNIQUE | Prevents duplicate non-NULL values |
| NOT NULL | Prevents a column from containing NULL |

**Remember:** Good database design starts with understanding what data your application needs, how that data should be organized, and how different tables relate to one another.