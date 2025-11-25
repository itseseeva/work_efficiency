"""Отчет по эффективности по позициям."""
from collections import defaultdict
from typing import List, Dict, Any
from reports.base import BaseReport


class PerformanceReport(BaseReport):
    """Отчет со средней эффективностью по позициям."""
    
    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет по эффективности.
        
        Группирует данные по позициям и вычисляет среднюю эффективность.
        Результат сортируется по эффективности (по убыванию).
        
        Args:
            data: Список словарей с данными сотрудников
            
        Returns:
            Список словарей с позициями и средней эффективностью
        """
        position_performance = defaultdict(list)
        
        for row in data:
            position = row['position']
            performance = float(row['performance'])
            position_performance[position].append(performance)
        
        result = []
        for position, performances in position_performance.items():
            avg_performance = sum(performances) / len(performances)
            result.append({
                'position': position,
                'average_performance': round(avg_performance, 2)
            })
        
        result.sort(key=lambda x: x['average_performance'], reverse=True)
        return result

