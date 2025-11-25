"""Утилиты для работы с файлами."""
import csv
from typing import List, Dict, Any


def read_csv_files(file_paths: List[str]) -> List[Dict[str, Any]]:
    """
    Читает данные из нескольких CSV файлов.
    
    Args:
        file_paths: Список путей к CSV файлам
        
    Returns:
        Список словарей с данными из всех файлов
        
    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если файл пустой или имеет неверный формат
    """
    all_data = []
    
    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list[dict[str | Any, str | Any]][dict[str | Any, str | Any]](reader)
                
                if not rows:
                    raise ValueError(f"Файл {file_path} пустой")
                
                all_data.extend(rows)
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл {file_path} не найден")
        except Exception as e:
            raise ValueError(f"Ошибка при чтении файла {file_path}: {e}")
    
    return all_data

