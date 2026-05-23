from pathlib import Path
import allure
import psycopg
import pytest
import requests
import json
from http import HTTPStatus
from config.api_config import BASE_URL, DB_CONFIG
from jsonschema import validate
import yaml


@allure.suite("Тесты на эндпоинты GET и PUT /series")
class TestSeries:
    @allure.title("Проверяем схему ответа JSON")
    @pytest.mark.parametrize("series_data", [0, 1, 3], indirect=True, ids=["0_rows", "1_row", "3_rows"])
    def test_get_series(self, series_data):
        # Читаем YAML schema
        schema_path = Path("schemas/series_schema.yml")
        schema = yaml.safe_load(schema_path.read_text(encoding="utf-8"))

        # ===== 1. ЛОГИРОВАНИЕ ЗАПРОСА =====
        request_url = BASE_URL + "/series"
        request_headers = {'Content-Type': 'application/json'}

        allure.attach(request_url, "🌐 URL запроса", allure.attachment_type.TEXT)
        allure.attach(
            json.dumps(request_headers, ensure_ascii=False, indent=2),
            "📋 Заголовки запроса",
            allure.attachment_type.JSON
        )
        allure.attach("GET запрос - тело отсутствует", "📦 Тело запроса", allure.attachment_type.TEXT)

        # ===== 2. ВЫПОЛНЕНИЕ =====
        response = requests.get(request_url)

        # ===== 3. ЛОГИРОВАНИЕ ОТВЕТА =====
        allure.attach(f"HTTP {response.status_code}", "📊 Код ответа", allure.attachment_type.TEXT)
        allure.attach(
            json.dumps(dict(response.headers), ensure_ascii=False, indent=2),
            "📋 Заголовки ответа",
            allure.attachment_type.JSON
        )
        allure.attach(response.text, "📦 Тело ответа", allure.attachment_type.JSON)

        assert response.status_code == HTTPStatus.OK
        body = response.json()

        assert len(body) == series_data
        validate(instance=body, schema=schema)

    @pytest.mark.parametrize(
        "field, update_value, expected_value",
        [
            ("name", "Во все тяжкие отредактированное", "Во все тяжкие отредактированное"),
            ("photo", "https://new-photo.com/image.jpg", "https://new-photo.com/image.jpg"),
            ("rating", 9, 9),
            ("status", "watching", "watching"),
            ("review", "новый отзыв", "новый отзыв")
        ],
        ids=["name", "photo", "rating", "status", "review"]
    )
    @allure.title("Редактируем сериал")
    def test_put_series_field(self, add_series, field, update_value, expected_value):
        series_id = add_series

        # базовый сериал (полный объект)
        base_series = {
            "name": "Во все тяжкие",
            "photo": "https://basket-05.wbbasket.ru/vol776/part77691/77691501/images/big/1.webp",
            "rating": 10,
            "status": "watched",
            "review": "тест"
        }
        with allure.step("меняем только 1 поле"):
            base_series[field] = update_value

        # ===== 1. ЛОГИРОВАНИЕ ЗАПРОСА =====
        request_url = f"{BASE_URL}/series/{series_id}"
        request_headers = {'Content-Type': 'application/json'}

        allure.attach(request_url, "🌐 URL запроса", allure.attachment_type.TEXT)
        allure.attach(
            json.dumps(request_headers, ensure_ascii=False, indent=2),
            "📋 Заголовки запроса",
            allure.attachment_type.JSON
        )
        allure.attach(
            json.dumps(base_series, ensure_ascii=False, indent=2),
            "📦 Тело запроса",
            allure.attachment_type.JSON
        )

        # ===== 2. ВЫПОЛНЕНИЕ =====
        response = requests.put(
            request_url,
            json=base_series  # Полный объект
        )

        # ===== 3. ЛОГИРОВАНИЕ ОТВЕТА =====
        allure.attach(f"HTTP {response.status_code}", "📊 Код ответа", allure.attachment_type.TEXT)
        allure.attach(
            json.dumps(dict(response.headers), ensure_ascii=False, indent=2),
            "📋 Заголовки ответа",
            allure.attachment_type.JSON
        )
        allure.attach(response.text, "📦 Тело ответа", allure.attachment_type.JSON)

        assert response.status_code == HTTPStatus.OK

        with allure.step("Проверяем в БД"):
            with psycopg.connect(**DB_CONFIG) as conn:
                with conn.cursor() as cursor:
                    cursor.execute(f"SELECT {field} FROM series WHERE id = %s", (series_id,))
                    result = cursor.fetchone()[0]
                    assert result == expected_value
