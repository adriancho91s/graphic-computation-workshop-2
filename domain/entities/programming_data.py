"""
Domain entities for programming workshop data structures.
"""

from dataclasses import dataclass
from typing import List, Dict, Any, Tuple, Optional
from enum import Enum


class GradeScale(Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"


@dataclass
class CalculatorResult:
    operation: str
    operand1: float
    operand2: float
    result: float
    success: bool
    error_message: Optional[str] = None


@dataclass
class FilterResult:
    original_list: List[int]
    filtered_list: List[int]
    filter_criteria: str


@dataclass
class TemperatureConversion:
    celsius_values: List[float]
    fahrenheit_values: List[float]
    formula_used: str = "F = (C * 9/5) + 32"


@dataclass
class GradeConversion:
    numeric_grades: List[float]
    letter_grades: List[str]
    scale_used: Dict[str, str]


@dataclass
class WordCount:
    original_text: str
    word_frequencies: Dict[str, int]
    total_words: int
    unique_words: int


@dataclass
class SearchResult:
    target_element: Any
    found_index: int
    search_list: List[Any]
    found: bool


@dataclass
class ParenthesesValidation:
    input_string: str
    is_valid: bool
    error_position: Optional[int] = None


@dataclass
class SortingResult:
    original_data: List[Tuple[str, int]]
    sorted_data: List[Tuple[str, int]]
    sorting_criteria: str


@dataclass
class PasswordGeneration:
    password: str
    length: int
    criteria_met: Dict[str, bool]
    strength_score: int


@dataclass
class Contact:
    name: str
    phone: str

    def __str__(self) -> str:
        return f"{self.name}: {self.phone}"


@dataclass
class PhoneBookOperation:
    operation_type: str
    contact: Optional[Contact]
    result: bool
    message: str
    phonebook_size: int