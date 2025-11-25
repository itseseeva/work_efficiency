"""Тесты для утилит."""
import pytest
import tempfile
import os
from utils import read_csv_files


def test_read_csv_files_single_file():
    """Тест чтения одного CSV файла."""
    content = """name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,"Python, Django",API Team,5
Maria Petrova,Frontend Developer,38,4.7,"React, TypeScript",Web Team,4"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(content)
        temp_path = f.name
    
    try:
        data = read_csv_files([temp_path])
        assert len(data) == 2
        assert data[0]['name'] == 'Alex Ivanov'
        assert data[0]['position'] == 'Backend Developer'
        assert data[1]['name'] == 'Maria Petrova'
    finally:
        os.unlink(temp_path)


def test_read_csv_files_multiple_files():
    """Тест чтения нескольких CSV файлов."""
    content1 = """name,position,completed_tasks,performance,skills,team,experience_years
Alex,Backend Developer,45,4.8,"Python",API Team,5"""
    
    content2 = """name,position,completed_tasks,performance,skills,team,experience_years
Maria,Frontend Developer,38,4.7,"React",Web Team,4"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f1:
        f1.write(content1)
        temp_path1 = f1.name
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f2:
        f2.write(content2)
        temp_path2 = f2.name
    
    try:
        data = read_csv_files([temp_path1, temp_path2])
        assert len(data) == 2
        assert data[0]['name'] == 'Alex'
        assert data[1]['name'] == 'Maria'
    finally:
        os.unlink(temp_path1)
        os.unlink(temp_path2)


def test_read_csv_files_not_found():
    """Тест обработки отсутствующего файла."""
    with pytest.raises(FileNotFoundError):
        read_csv_files(['nonexistent.csv'])


def test_read_csv_files_empty():
    """Тест обработки пустого файла."""
    content = """name,position,completed_tasks,performance,skills,team,experience_years"""
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        f.write(content)
        temp_path = f.name
    
    try:
        with pytest.raises(ValueError, match="пустой"):
            read_csv_files([temp_path])
    finally:
        os.unlink(temp_path)

