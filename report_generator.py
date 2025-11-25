#!/usr/bin/env python3
"""Скрипт для генерации отчетов из CSV файлов."""
import argparse
import sys
from tabulate import tabulate
from utils import read_csv_files
from reports import PerformanceReport


def get_report_class(report_name: str):
    """
    Возвращает класс отчета по имени.
    
    Args:
        report_name: Название отчета
        
    Returns:
        Класс отчета
        
    Raises:
        ValueError: Если отчет не найден
    """
    reports = {
        'performance': PerformanceReport,
    }
    
    if report_name not in reports:
        available = ', '.join(reports.keys())
        raise ValueError(
            f"Отчет '{report_name}' не найден. "
            f"Доступные отчеты: {available}"
        )
    
    return reports[report_name]


def main():
    """Основная функция скрипта."""
    parser = argparse.ArgumentParser(
        description='Генератор отчетов из CSV файлов'
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Пути к CSV файлам с данными'
    )
    parser.add_argument(
        '--report',
        required=True,
        help='Название отчета для генерации'
    )
    
    args = parser.parse_args()
    
    try:
        data = read_csv_files(args.files)
        report_class = get_report_class(args.report)
        report = report_class()
        result = report.generate(data)
        
        if not result:
            print("Нет данных для отображения")
            return
        
        headers = list(result[0].keys())
        rows = [[row[h] for h in headers] for row in result]
        print(tabulate(rows, headers=headers, tablefmt='grid'))
        
    except (FileNotFoundError, ValueError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Неожиданная ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

