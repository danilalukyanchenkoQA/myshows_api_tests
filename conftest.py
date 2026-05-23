import pytest
import psycopg
from pathlib import Path
from config.api_config import DB_CONFIG


@pytest.fixture(scope="function")
def series_data(request):
    row_count = 0

    if hasattr(request, 'param'):  # Обработка request.param
        if request.param == 1:
            sql_file = Path("data/series.sql")
        else:
            sql_file = Path(f"data/series_{request.param}.sql")

        sql_script = sql_file.read_text(encoding="utf-8")

        with psycopg.connect(**DB_CONFIG) as conn:
            with conn.cursor() as cursor:
                for cmd in sql_script.split(';'):
                    cmd = cmd.strip()
                    if cmd: cursor.execute(cmd)
                conn.commit()
                cursor.execute("SELECT COUNT(*) FROM series;")
                row_count = cursor.fetchone()[0]

    yield row_count  # 0, 1 или 3

    # TEARDOWN
    with psycopg.connect(**DB_CONFIG) as conn:
        cursor = conn.cursor()
        cursor.execute("TRUNCATE TABLE series RESTART IDENTITY CASCADE;")
        conn.commit()


@pytest.fixture(scope="function")
def add_series():
    """Создает сериал → возвращает ID → удаляет ТОЛЬКО его"""
    with psycopg.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cursor:
            # SETUP: чистая БД
            cursor.execute("TRUNCATE TABLE series RESTART IDENTITY CASCADE;")
            conn.commit()

            # INSERT тестовый сериал
            cursor.execute("""
                INSERT INTO series (name, photo, rating, status, review) 
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id
            """, ('Во все тяжкие', 'https://basket-05.wbbasket.ru/vol776/part77691/77691501/images/big/1.webp', 10, 'watched', 'тест'))
            series_id = cursor.fetchone()[0]
            conn.commit()

            yield series_id  # Тест использует ID

            # TEARDOWN: ТОЛЬКО эта запись!
            cursor.execute("DELETE FROM series WHERE id = %s", (series_id,))
            conn.commit()