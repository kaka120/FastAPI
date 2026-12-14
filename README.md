# FastAPI CRUD with MySQL

A small, layered FastAPI application for creating, reading, updating, and deleting items. It uses SQLAlchemy 2, MySQL, and Pydantic v2.

## Requirements

- Python 3.10+
- MySQL 8+ (or a compatible MySQL server)

## Setup

1. Create a database and a MySQL user with permission to access it. For example, using a MySQL account that can create databases:

   ```sql
   CREATE DATABASE fastapi_crud CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

2. Create and activate a virtual environment, then install dependencies:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   On Windows PowerShell, activate it with `.venv\Scripts\Activate.ps1`.

3. Configure the database connection:

   ```bash
   cp .env.example .env
   ```

   Edit `.env` and set `DATABASE_URL` to your MySQL credentials, database, and host. Example:

   ```dotenv
   DATABASE_URL=mysql+pymysql://root:your_password@localhost:3306/fastapi_crud?charset=utf8mb4
   ```

   URL-encode special characters in the username or password.

4. Start the development server from the project root:

   ```bash
   uvicorn app.main:app --reload
   ```

   The application creates the `items` table on startup. The MySQL server and configured database must be available.

## API

Interactive API documentation: <http://127.0.0.1:8000/docs>

All item endpoints are under `/api/v1/items`:

| Method | Path | Behavior |
| --- | --- | --- |
| `POST` | `/api/v1/items` | Create an item; returns `201` |
| `GET` | `/api/v1/items` | List items; supports `skip` and `limit` query parameters |
| `GET` | `/api/v1/items/{item_id}` | Get one item; returns `404` if it does not exist |
| `PUT` | `/api/v1/items/{item_id}` | Replace an item; returns `404` if it does not exist |
| `DELETE` | `/api/v1/items/{item_id}` | Delete an item; returns `204`, or `404` if it does not exist |

Example create request:

```json
{
  "name": "Notebook",
  "description": "A lined notebook",
  "price": "4.99"
}
```

`name` is required, `description` is optional, and `price` must be greater than zero with up to two decimal places. `PUT` requires the same fields as creation; send `description: null` to clear it.

## Project structure

```text
app/
├── api/v1/
│   ├── endpoints/items.py   # HTTP routes and status codes
│   └── router.py            # Versioned API router
├── core/config.py           # Environment-based settings
├── db/
│   ├── base.py             # SQLAlchemy declarative base
│   └── session.py          # Engine, session factory, DB dependency
├── models/item.py           # SQLAlchemy table model
├── repositories/
│   └── item_repository.py   # Database queries and persistence
├── schemas/item.py          # Pydantic request/response validation
├── services/item_service.py # Application operations
└── main.py                  # FastAPI app and startup table creation
```

The request flow is **router → service → repository → database**. Pydantic schemas validate API input and shape API output; SQLAlchemy models define database tables.

## Notes

- `.env` is local configuration and should not be committed. `.env.example` contains a placeholder connection string.
- `Base.metadata.create_all()` is convenient for this starter application. For production schema changes, use a migration tool such as Alembic instead.
- The database user needs permission to create tables when the application starts.
