
import os

from sqlalchemy import DateTime, create_engine, inspect, text
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./lavash.db")

# Neon URL formatini SQLAlchemy uchun moslashtiramiz
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://",
        "postgresql+psycopg://",
        1
    )
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://",
        "postgresql+psycopg://",
        1
    )

# SQLite uchun alohida sozlama
connect_args = (
    {"check_same_thread": False}
    if DATABASE_URL.startswith("sqlite")
    else {}
)

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


class Base(DeclarativeBase):
    pass


def migrate() -> None:
    """Mavjud jadvallarga yangi ustunlarni qo'shadi."""
    insp = inspect(engine)

    with engine.begin() as conn:
        for table in Base.metadata.sorted_tables:
            if not insp.has_table(table.name):
                continue

            existing = {
                c["name"]
                for c in insp.get_columns(table.name)
            }

            for col in table.columns:
                if col.name in existing:
                    continue

                ddl = (
                    f'ALTER TABLE "{table.name}" ADD COLUMN "{col.name}" '
                    f"{col.type.compile(engine.dialect)}"
                )

                default = col.default
                value = (
                    default.arg
                    if default is not None and default.is_scalar
                    else None
                )

                if isinstance(value, bool):
                    ddl += f" DEFAULT {int(value)}"
                elif isinstance(value, (int, float)):
                    ddl += f" DEFAULT {value}"
                elif isinstance(value, str):
                    ddl += " DEFAULT '" + value.replace("'", "''") + "'"

                conn.execute(text(ddl))

                if isinstance(col.type, DateTime):
                    conn.execute(
                        text(
                            f'UPDATE "{table.name}" '
                            f'SET "{col.name}" = CURRENT_TIMESTAMP '
                            f'WHERE "{col.name}" IS NULL'
                        )
                    )


def get_db():
    """Har bir so'rov uchun alohida DB sessiya."""
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
