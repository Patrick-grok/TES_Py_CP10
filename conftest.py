import os
from pathlib import Path

import psycopg
import pytest

HERE = Path(__file__).parent


@pytest.fixture(scope="session")
def db_url():
    if url := os.getenv("DATABASE_URL"):
        yield url
        return
    from testcontainers.community.postgres import PostgresContainer

    with PostgresContainer("postgres:17-alpine", driver=None) as pg:
        yield pg.get_connection_url()


@pytest.fixture
def db(db_url):
    with psycopg.connect(db_url) as conn:
        conn.execute((HERE / "schema.sql").read_text(encoding="utf-8"))
        conn.execute((HERE / "seed.sql").read_text(encoding="utf-8"))
        yield conn
        conn.rollback()
