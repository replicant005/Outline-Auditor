from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from config.settings import DATABASE_URL, DB_POOL_SIZE, DB_MAX_OVERFLOW, DB_ECHO


def create_database_engine() -> Engine:
    """Create and return a SQLAlchemy engine instance."""
    return create_engine(
        DATABASE_URL,
        pool_size=DB_POOL_SIZE,
        max_overflow=DB_MAX_OVERFLOW,
        echo=DB_ECHO,
        future=True
    )


# Global engine instance
engine = create_database_engine()
