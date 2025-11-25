"""Тесты для отчета по эффективности."""
from reports.performance import PerformanceReport


def test_performance_report_single_position():
    """Тест отчета для одной позиции."""
    data = [
        {'position': 'Backend Developer', 'performance': '4.8'},
        {'position': 'Backend Developer', 'performance': '4.6'},
    ]
    
    report = PerformanceReport()
    result = report.generate(data)
    
    assert len(result) == 1
    assert result[0]['position'] == 'Backend Developer'
    assert result[0]['average_performance'] == 4.7


def test_performance_report_multiple_positions():
    """Тест отчета для нескольких позиций."""
    data = [
        {'position': 'Backend Developer', 'performance': '4.8'},
        {'position': 'Frontend Developer', 'performance': '4.7'},
        {'position': 'Backend Developer', 'performance': '4.6'},
    ]
    
    report = PerformanceReport()
    result = report.generate(data)
    
    assert len(result) == 2
    assert result[0]['position'] == 'Backend Developer'
    assert result[0]['average_performance'] == 4.7
    assert result[1]['position'] == 'Frontend Developer'
    assert result[1]['average_performance'] == 4.7


def test_performance_report_sorting():
    """Тест сортировки по эффективности."""
    data = [
        {'position': 'Low', 'performance': '4.0'},
        {'position': 'High', 'performance': '5.0'},
        {'position': 'Medium', 'performance': '4.5'},
    ]
    
    report = PerformanceReport()
    result = report.generate(data)
    
    assert result[0]['position'] == 'High'
    assert result[1]['position'] == 'Medium'
    assert result[2]['position'] == 'Low'


def test_performance_report_empty_data():
    """Тест отчета с пустыми данными."""
    report = PerformanceReport()
    result = report.generate([])
    assert result == []

