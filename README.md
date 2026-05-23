MyShows API Tests 🚀
Автоматизированные тесты REST API MyShows.me на Python + pytest + Docker Compose.
Тестирует эндпоинт GET /series и PUT /series/{id} с подготовкой тестовых данных через psycopg.

✨ Технологии
🧪 pytest 9.0.2 - тестовый фреймворк
🌐 requests 2.32.5 - HTTP клиент
🗄️ psycopg 3.3.2 - PostgreSQL драйвер
📊 Allure 2.15.3 - отчёты
📋 JSON Schema - валидация ответов
🐳 Docker Compose - БД + API + тесты

📁 Структура проекта
text
myshows_api_tests/
├── docker-compose.yml     # 🆕 БД + Backend + Тесты
├── Dockerfile            # Контейнер pytest
├── conftest.py           # Фикстуры БД (series_data, add_series)
├── config/api_config.py  # os.getenv() для Docker
├── data/series.sql       # SQL для тестовых данных
├── tests/test_my_films.py # 8 тестов GET/PUT
├── requirements.txt      # pytest + psycopg + allure
├── .env                 # POSTGRES_* + PORT=8000
└── .gitignore

🚀 Запуск одним файлом (рекомендуется)
Docker Compose (БД + API + Тесты)
bash
git clone https://gitlab.com/TVOY_LOGIN/myshows_api_tests.git
cd myshows_api_tests

# 🟢 Запуск (5 сек)
docker compose up --build api-tests

# Логи тестов
docker compose logs api-tests

# Allure отчёт
allure serve ./allure-results
Остановка
bash
docker compose down  # Сохранит БД
docker compose down -v --rmi all  # Полная очистка

🧪 Локальный запуск (без Docker)
bash
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

pip install -r requirements.txt
pytest --alluredir=allure-results -v
allure serve ./allure-results
📊 Allure отчёты
./allure-results/ — сырые JSON данные (volume)
allure serve ./allure-results — интерактивный дашборд
allure generate ./allure-results -o report --single-file — HTML файл

🎯 Тестируется
✅ GET /series — 0/1/3 записи, пагинация
✅ PUT /series/{id} — name/photo/rating/status/review
✅ JSON Schema — структура ответа
✅ PostgreSQL — фикстуры SQL (TRUNCATE + INSERT)