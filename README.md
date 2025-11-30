# Автор: Разумов Алексей
Diplom3 Проект автоматизации тестирования сервиса "Stellar burgers"

Функциональность протестирована в Google Chrome и Mozilla Firefox. Результаты оформлены в виде Allure-отчёта.
Тестируемые элементы описаны в соответствии с паттерном Page Object.

## Установка и запуск

Установка зависимостей:

`pip install -r requirements.txt`

Запуск тестов:

`pytest -v`


Запуск автотестов и создание отчета о тестировании в Allure:

`pytest --alluredir=allure_results`

Создание отчета из результатов тестов:

`allure serve ./allure_results`

Генерация отчета из результатов тестов:

`allure generate ./allure_results/ -o allure_report `


## Структура проекта

- Diplom_3/
  - allure_report/ # Allure-отчёт 
  - data/ # данные для тестов
  - helpers/ # классы и методы для ручек
  - locators/ # локаторы для поиска элементов
  - pages/ # классы и методы для страниц сайта
  - tests/  # выполненные автотесты
  - conftest.py # фикстуры 
  - README.md # текущий файл
  - requirements.txt # файл для установки зависимостей проекта