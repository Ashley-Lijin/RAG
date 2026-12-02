# Python for Web Development

Python is a common choice for HTTP APIs, server-rendered sites, and the backend behind a separate frontend. The language's role is request handling, validation, persistence, and integration. Static assets and rich client UI usually live elsewhere.

## Frameworks

| Framework | Style | Typical fit |
| --- | --- | --- |
| Django | Batteries included: ORM, admin, auth, templates | Content sites and products that want one integrated stack |
| Flask | Small core, add extensions | Small services and apps that pick their own pieces |
| FastAPI | ASGI, type hints, automatic OpenAPI | JSON APIs, especially with Pydantic models |
| Starlette | ASGI toolkit under FastAPI | Custom async services |

Django's ORM, migrations, admin, and auth save time when the product is mostly records and pages. FastAPI fits services whose contract is a JSON schema. Flask sits between them.

WSGI (PEP 3333) is the sync server interface used by Django and Flask. ASGI is the async interface used by FastAPI and Django's async views. Gunicorn, Uvicorn, and Granian are common process managers in front of the app. A reverse proxy such as nginx or a platform load balancer terminates TLS and serves static files.

## A small request path

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ItemIn(BaseModel):
    name: str
    qty: int

@app.post("/items")
def create_item(item: ItemIn) -> dict:
    return {"name": item.name, "qty": item.qty}
```

Pydantic (or Django forms, or Marshmallow) validates input at the boundary. Do not trust `request.json` without a schema. Return explicit status codes. Map domain errors to HTTP errors in one place.

## Data and sessions

Relational data usually goes through Django's ORM, SQLAlchemy, or a thin driver such as `psycopg` for PostgreSQL. Migrations live in the repository and run as a deploy step. Keep transactions short. N+1 query problems show up when a loop issues one query per row. Eager-load or write a join.

Session cookies should be signed, `HttpOnly`, and `Secure` in production. Passwords are stored as slow hashes (Django's default hashers, or `argon2-cffi`), never as plaintext or a single SHA-256. CSRF protection matters for cookie-authenticated browser forms. Token auth (often OAuth 2.0 / OIDC via a provider) fits APIs and single-page apps.

## Operating a Python web app

- Run behind a process manager with more than one worker when the work is I/O bound.
- Log request ids. Emit structured logs.
- Set timeouts on outbound HTTP calls.
- Put configuration in the environment, not in source.
- Serve user uploads from object storage, not from the app disk.

Python web stacks scale horizontally. CPU-heavy work belongs in a queue (`celery`, `rq`, `dramatiq`, or a cloud task service) so request workers stay free.
