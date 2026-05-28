import os
import sqlite3
import pytest
from fastapi.testclient import TestClient

TEST_DB = "test.db"

os.environ["DB_PATH"] = TEST_DB

from main import app, init_db

@pytest.fixture(scope="function")
def db_test():

    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

    conn = sqlite3.connect(TEST_DB)
    conn.row_factory = sqlite3.Row

    conn.execute("""
        CREATE TABLE produtos (
            nome TEXT PRIMARY KEY,
            preco REAL,
            estoque INTEGER
        )
    """)

    conn.execute("""
        INSERT INTO produtos VALUES
        ('teclado', 200.0, 10),
        ('mouse', 100.0, 5),
        ('monitor', 500.0, 0)
    """)

    conn.commit()
    conn.close()

    yield

    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)

@pytest.fixture
def client(db_test):
    with TestClient(app) as c:
        yield c