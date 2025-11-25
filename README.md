# Генератор отчетов<img width="771" height="791" alt="image" src="https://github.com/user-attachments/assets/ecaedadd-0268-44c6-977d-c4beb79738d6" />


Скрипт для генерации отчетов из CSV файлов с данными о сотрудниках.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

```bash
python report_generator.py --files test_data/employees1.csv test_data/employees2.csv --report performance
```

Параметры:
- `--files` - пути к CSV файлам (можно несколько)
- `--report` - название отчета (`performance`)

## Добавление нового отчета

1. Создайте класс в `reports/`, наследующийся от `BaseReport`
2. Реализуйте метод `generate(data)` → список словарей
3. Зарегистрируйте в `report_generator.py` в `get_report_class()`

```python
# reports/new_report.py
from reports.base import BaseReport

class NewReport(BaseReport):
    def generate(self, data):
        return result  # список словарей
```

```python
# report_generator.py
from reports.new_report import NewReport

reports = {
    'performance': PerformanceReport,
    'new_report': NewReport,
}
```

## Тесты

```bash
pytest
pytest --cov=. --cov-report=term-missing
```

