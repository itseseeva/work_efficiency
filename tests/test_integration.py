"""Интеграционные тесты."""
import pytest
import tempfile
import os
import subprocess
import sys


def get_project_root():
    """Возвращает корневую директорию проекта."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_script_with_valid_files():
    """Тест запуска скрипта с валидными файлами."""
    content = """name,position,completed_tasks,performance,skills,team,experience_years
Alex,Backend Developer,45,4.8,"Python",API Team,5
Maria,Frontend Developer,38,4.7,"React",Web Team,4"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write(content)
        temp_path = f.name
    
    try:
        script_path = os.path.join(get_project_root(), 'report_generator.py')
        result = subprocess.run(
            [sys.executable, script_path, '--files', temp_path, '--report', 'performance'],
            capture_output=True,
            text=True,
            cwd=get_project_root()
        )
        
        assert result.returncode == 0
        assert 'position' in result.stdout
        assert 'average_performance' in result.stdout
    finally:
        os.unlink(temp_path)


def test_script_with_invalid_report():
    """Тест запуска скрипта с неверным отчетом."""
    content = """name,position,completed_tasks,performance,skills,team,experience_years
Alex,Backend Developer,45,4.8,"Python",API Team,5"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write(content)
        temp_path = f.name
    
    try:
        script_path = os.path.join(get_project_root(), 'report_generator.py')
        result = subprocess.run(
            [sys.executable, script_path, '--files', temp_path, '--report', 'invalid'],
            capture_output=True,
            text=True,
            cwd=get_project_root()
        )
        
        assert result.returncode != 0
        assert 'invalid' in result.stderr
    finally:
        os.unlink(temp_path)


def test_script_with_missing_file():
    """Тест запуска скрипта с отсутствующим файлом."""
    script_path = os.path.join(get_project_root(), 'report_generator.py')
    result = subprocess.run(
        [sys.executable, script_path, '--files', 'nonexistent.csv', '--report', 'performance'],
        capture_output=True,
        text=True,
        cwd=get_project_root()
    )
    
    assert result.returncode != 0
    assert 'nonexistent.csv' in result.stderr

