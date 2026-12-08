"""Библиотека автоматизированного тестирования функций Python.

Публичные классы: Test, TestResult и TestSystem.
"""

from .test_framework import Test, TestResult, get_test_classes
from .test_system import TestSystem

__all__ = ["Test", "TestResult", "TestSystem", "get_test_classes"]
