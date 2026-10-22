# Redis cache

A Kelor Block that adds a Redis client and a health route to a FastAPI backend.

It is made for the [FastAPI Base](https://github.com/kelor-examples/example-fastapi-base), and works with any Base that has the standard `# kelor:imports` and `# kelor:routes` placeholders in `backend/app/main.py`.

## What it adds

- `backend/app/core/cache.py`: `get_redis()`, which connects to the server in the `REDIS_URL` environment variable (by default a Redis server on the same machine), and a `GET /api/v1/cache/health` route that reports whether it answers.
- The `redis` package, and `fakeredis` for tests, in `backend/pyproject.toml`.
- In `backend/app/main.py`: the router, included under the API prefix.

## Use it

Kelor doesn't update the template's `uv.lock`, so run `uv lock` at the project root after generating. Then run a Redis server, set `REDIS_URL` if it is not on the same machine, and use `get_redis()` wherever you need the client:

```python
from app.core.cache import get_redis

get_redis().set("greeting", "hello", ex=60)
```
