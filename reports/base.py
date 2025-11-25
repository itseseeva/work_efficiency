"""Базовый класс для отчетов."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):
    """Базовый класс для всех отчетов."""
    
    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет на основе данных.
        
        Args:
            data: Список словарей с данными сотрудников
            
        Returns:
            Список словарей с результатами отчета
        """
        pass

