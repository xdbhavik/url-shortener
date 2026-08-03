# URL Shortener API

## Overview

This project is a simple URL Shortener API built using FastAPI and PostgreSQL.

The API accepts a long URL, generates a unique short code, stores the mapping in a PostgreSQL database, and redirects users to the original URL when the short code is accessed.

If a URL has already been shortened previously, the API returns the existing short URL instead of creating a duplicate record.

---

## Features

- Shorten long URLs
- Redirect to the original URL using a short code
- PostgreSQL database storage
- Automatic URL validation using Pydantic
- Duplicate URL detection
- Interactive Swagger API documentation

---

## Technologies Used

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy 2.0
- Pydantic
- Uvicorn
- python-dotenv

---

## Project Structure

```
url-shortener/
│
├── app/
│   ├── config.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── utils.py
│
├── .env.example
├── requirements.txt
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Database

Create a PostgreSQL database named:

```
url_shortener
```

---

## Environment Variables

Create a `.env` file using the provided `.env.example`.

Example:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/url_shortener
BASE_URL=http://localhost:8000
```

---

## Installation

### Using uv

Install dependencies:

```bash
uv sync
```

Run the application:

```bash
uv run uvicorn app.main:app --reload
```

### Using pip

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

## API Documentation

After running the application, open:

```
http://localhost:8000/docs
```

Swagger UI can be used to test all endpoints.

---

## API Endpoints

### POST /shorten

Creates a shortened URL.

Request

```json
{
    "url": "https://google.com"
}
```

Example Response

```json
{
    "short_url": "http://localhost:8000/Ab12Cd"
}
```

---

### GET /{short_code}

Redirects the client to the original URL.

Example

```
GET /Ab12Cd
```

Returns

```
307 Temporary Redirect
```

---

## Design Decisions

- SQLAlchemy 2.0 is used for database operations.
- Pydantic validates incoming URLs.
- Duplicate URLs return the previously generated short URL instead of creating duplicate database records.
- Environment variables are managed using `.env`.
- The project separates routing, database models, CRUD operations, schemas, and utility functions for better maintainability.

---

## How to Run

1. Create the PostgreSQL database.
2. Configure the `.env` file.
3. Install dependencies.
4. Start the server.
5. Open:

```
http://localhost:8000/docs
```

6. Test the API using Swagger UI.

---

## Author

Bhavik Patel