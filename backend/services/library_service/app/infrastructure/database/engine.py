from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


def create_database() -> Engine:
    # Psycopg reads the PG* environment directly, keeping secrets out of the URL.
    return create_engine(
        "postgresql+psycopg://",
        connect_args={"connect_timeout": 3},
        pool_pre_ping=True,
        pool_timeout=3,
        hide_parameters=True,
    )
