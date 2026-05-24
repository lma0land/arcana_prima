# Кодекс Нитей — Аркана Прима

Комплексный Python-проект: ООП · Тестирование · CI/CD

## Структура

```
arcana_prima/
├── src/
│   ├── threads.py      # Инкапсуляция: класс Thread и наследники
│   ├── spells.py       # Наследование + Полиморфизм: иерархия Spell
│   ├── artifacts.py    # Абстракция: Artifact, CrystalCore, RuneMatrix
│   ├── caster.py       # Класс Caster — Нитяр
│   └── main.py         # Демонстрационный сценарий
├── tests/
│   └── test_algorithms.py  # Автотесты (coverage ≥ 90%)
├── .github/workflows/
│   └── ci.yml          # GitHub Actions CI/CD
├── requirements.txt
├── ARCHITECTURE.md
└── README.md
```

## Запуск

```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск демо
python src/main.py

# Запуск тестов
pytest tests/ -v

# Покрытие кода
coverage run -m pytest tests/
coverage report -m
coverage html

# HTML-отчёт
pytest --html=report.html --self-contained-html
```

## CI/CD

GitHub Actions автоматически запускает тесты при каждом `push` или `pull_request` в ветку `main`.
