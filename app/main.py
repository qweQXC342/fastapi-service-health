import os

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import JSONResponse

load_dotenv()

app = FastAPI(title="Service Health API", version="1.0.0")


async def check_database(database_url: str) -> bool:
    """Check that PostgreSQL accepts a connection and executes a query."""
    try:
        async with await psycopg.AsyncConnection.connect(
            database_url, connect_timeout=2
        ) as connection:
            await connection.execute("SELECT 1")
        return True
    except psycopg.Error:
        return False


@app.get("/")
async def root() -> dict[str, str]:
    return {"service": "Service Health API", "version": app.version}


@app.get("/health")
async def health() -> JSONResponse:
    database_url = os.getenv("DATABASE_URL", "").strip()
    if not database_url:
        return JSONResponse({"status": "ok", "database": "not_configured"})

    if not await check_database(database_url):
        return JSONResponse(
            {"status": "unhealthy", "database": "unavailable"}, status_code=503
        )
    return JSONResponse({"status": "ok", "database": "ok"})
