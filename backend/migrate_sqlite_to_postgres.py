
from pathlib import Path

from sqlalchemy import (
    MetaData,
    create_engine,
    select,
    func,
    text,
)

from app.database import engine as postgres_engine


# 1. SQLite bazasi manzili
sqlite_path = Path(__file__).parent / "lavash.db"

if not sqlite_path.exists():
    raise FileNotFoundError(f"SQLite baza topilmadi: {sqlite_path}")

sqlite_url = "sqlite:///" + sqlite_path.as_posix()
sqlite_engine = create_engine(sqlite_url)


def migrate_data():
    if postgres_engine.dialect.name != "postgresql":
        raise RuntimeError("DATABASE_URL PostgreSQL bo'lishi kerak!")

    source = MetaData()
    target = MetaData()

    source.reflect(bind=sqlite_engine)
    target.reflect(bind=postgres_engine)

    # 2. Manba va maqsad jadvallarini tekshirish
    tables = target.sorted_tables

    for table in tables:
        if table.name not in source.tables:
            raise RuntimeError(
                f"SQLite bazasida {table.name} jadvali topilmadi!"
            )

    # 3. PostgreSQL bazasi bo'sh ekanini tekshirish
    with postgres_engine.connect() as conn:
        for table in tables:
            count = conn.execute(
                select(func.count()).select_from(table)
            ).scalar_one()

            if count != 0:
                raise RuntimeError(
                    f"{table.name} jadvali bo'sh emas! "
                    "Ko'chirish to'xtatildi."
                )

    # 4. Ma'lumotlarni ko'chirish
    with sqlite_engine.connect() as source_conn:
        with postgres_engine.begin() as target_conn:

            for target_table in tables:
                source_table = source.tables[target_table.name]

                rows = source_conn.execute(
                    select(source_table)
                ).mappings().all()

                if not rows:
                    print(f"{target_table.name}: 0 ta yozuv")
                    continue

                target_columns = {
                    column.name for column in target_table.columns
                }

                data = [
                    {
                        key: value
                        for key, value in dict(row).items()
                        if key in target_columns
                    }
                    for row in rows
                ]

                target_conn.execute(target_table.insert(), data)

                print(
                    f"{target_table.name}: "
                    f"{len(data)} ta yozuv ko'chirildi"
                )

            # 5. Avtomatik ID ketma-ketligini moslashtirish
            preparer = postgres_engine.dialect.identifier_preparer

            for table in tables:
                primary_keys = list(table.primary_key.columns)

                if len(primary_keys) != 1:
                    continue

                pk = primary_keys[0]

                if not pk.type.python_type is int:
                    continue

                quoted_table = preparer.quote(table.name)
                quoted_pk = preparer.quote(pk.name)

                with target_conn.begin_nested():
                    sequence = target_conn.execute(
                        text(
                            "SELECT pg_get_serial_sequence("
                            ":table_name, :column_name)"
                        ),
                        {
                            "table_name": table.name,
                            "column_name": pk.name,
                        },
                    ).scalar()

                    if sequence:
                        target_conn.execute(
                            text(
                                f"SELECT setval("
                                f":sequence, "
                                f"COALESCE((SELECT MAX({quoted_pk}) "
                                f"FROM {quoted_table}), 1), "
                                f"EXISTS (SELECT 1 FROM {quoted_table})"
                                f")"
                            ),
                            {"sequence": sequence},
                        )

    print("\nBarcha ma'lumotlar muvaffaqiyatli ko'chirildi!")


if __name__ == "__main__":
    try:
        migrate_data()
    finally:
        sqlite_engine.dispose()
