# Introduction to Databases

Until now, we have been storing our posts in a Python list (`my_posts`). This is called **in-memory storage**.

The problem is that whenever our application restarts, all the stored posts disappear.

To solve this problem, we'll start working with databases.

## 1. What is a Database?

A database is an organized collection of data that can be stored, accessed, managed, and retrieved whenever needed.

In our application, posts are examples of data that we want to store permanently so we can retrieve them later.

Unlike our Python list, a database allows data to persist even after our application stops running.

## 2. What is a DBMS?

We don't usually interact with the database files or storage directly. Instead, we communicate with software called a **Database Management System (DBMS)**.

A DBMS sits between our application and the database.

It manages how data is stored, retrieved, updated, and deleted.

The basic interaction looks like this:

```text
Our Application
       |
       v
      DBMS
       |
       v
    Database
```

When we request data, the DBMS retrieves it from the database and sends the result back to our application.

## 3. Two Major Database Categories

There are two major categories we'll encounter:

### Relational Databases (SQL)

Relational databases organize data into tables containing rows and columns.

Examples:

- PostgreSQL
- MySQL
- Oracle Database
- Microsoft SQL Server

### NoSQL Databases

NoSQL databases use different data models rather than the traditional relational table structure. For example, some store data as documents or key-value pairs.

Examples:

- MongoDB
- Amazon DynamoDB

Both categories have different approaches to storing and managing data.

In this course, we'll focus on **relational databases**, specifically PostgreSQL.

## 4. Relational Databases and SQL

SQL stands for **Structured Query Language**.

It's the language commonly used to communicate with relational database management systems.

We use SQL commands to perform operations such as:

- Creating tables.
- Inserting data.
- Retrieving data.
- Updating records.
- Deleting records.

The basic communication looks like this:

```text
Our Application
       |
       v
   SQL Commands
       |
       v
      DBMS
       |
       v
    Database
```

The DBMS processes our commands and returns the requested results.

Although relational databases share the same SQL fundamentals, their implementations and supported features can differ slightly.

## 5. Introduction to PostgreSQL

PostgreSQL (often called Postgres) is a powerful, open-source relational database management system.

One useful feature is that a single PostgreSQL server instance can manage multiple separate databases.

For example:

```text
       PostgreSQL Server
              |
       -----------------
       |               |
   Database 1      Database 2
     (App 1)         (App 2)
```

This allows different applications to maintain separate databases without mixing their data.

It's also possible for one application to use multiple databases, depending on its requirements.

For our course project, we'll start with one database for our application.

## 6. The Default PostgreSQL Database

A standard PostgreSQL installation creates a default database named:

```text
postgres
```

PostgreSQL requires us to connect to a specific database, so this default database provides an initial database to connect to.

We'll eventually create a separate database for our FastAPI project rather than using the default `postgres` database for our application data.

## Important Takeaways

- A database stores organized data for future use.
- In-memory data disappears when the application stops, while database data persists.
- A DBMS manages communication between applications and databases.
- Relational databases organize data into tables.
- SQL is used to communicate with relational databases.
- PostgreSQL is the relational database we'll use in this course.
- One PostgreSQL server instance can manage multiple databases.

**Next:** Installing PostgreSQL and preparing our database environment.