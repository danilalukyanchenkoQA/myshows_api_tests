import os

# BASE_URL = "http://localhost/api/v1"
DB_CONFIG = {
    'host': os.getenv('MY_SHOWS_POSTGRES_HOST', '127.0.0.1'),
    'port': int(os.getenv('MY_SHOWS_POSTGRES_PORT', '5432')),
    'dbname': os.getenv('MY_SHOWS_POSTGRES_DB', 'my-shows-rating'),
    'user': os.getenv('MY_SHOWS_POSTGRES_USER', 'postgres'),
    'password': os.getenv('MY_SHOWS_POSTGRES_PASSWORD', '123456')
}

BASE_URL = os.getenv('MY_SHOWS_HOST', 'http://localhost:8000/api/v1')