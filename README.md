# Book Store REST API

A RESTful Book Store Management API built using Django REST Framework with JWT Authentication. The API allows users to register, authenticate, and manage book records through secure CRUD operations.

## Author

Jani Rose Lawwellman

## Features

* User Registration
* JWT Authentication
* User Login
* User Logout with Token Blacklisting
* Refresh Token Support
* Create Book
* List Books
* Search Books
* View Book Details
* Update Book
* Delete Book
* Owner-Based Access Control

## Tech Stack

* Python
* Django
* Django REST Framework
* SimpleJWT
* SQLite

## API Functionality

### Authentication

* Register User
* Login User
* Refresh Access Token
* Logout User

### Book Management

* Add New Book
* Retrieve All Books
* Search Books
* View Individual Book Details
* Update Existing Books
* Delete Books

## Repository Contents

* Django Source Code
* Postman Collection
* API Verification Script
* Testing Screenshots
* REST API Documentation

## Authentication

Protected endpoints require JWT Authentication.

Authorization header format:

```text
Authorization: Bearer <access_token>
```

## Project Status

Completed as part of Django REST Framework training and full-stack application development practice.
