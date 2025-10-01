"""
Domain use cases for the 10 programming exercises.
Each exercise is implemented as a separate use case following clean architecture principles.
"""

from typing import List, Dict, Tuple, Optional
import string
import random
import re
from domain.entities.programming_data import (
    CalculatorResult,
    FilterResult,
    TemperatureConversion,
    GradeConversion,
    WordCount,
    SearchResult,
    ParenthesesValidation,
    SortingResult,
    PasswordGeneration,
    Contact,
    PhoneBookOperation,
)


class CalculatorUseCase:
    """Exercise 1: Basic Calculator Operations"""

    def add(self, a: float, b: float) -> CalculatorResult:
        try:
            result = a + b
            return CalculatorResult("addition", a, b, result, True)
        except Exception as e:
            return CalculatorResult("addition", a, b, 0, False, str(e))

    def subtract(self, a: float, b: float) -> CalculatorResult:
        try:
            result = a - b
            return CalculatorResult("subtraction", a, b, result, True)
        except Exception as e:
            return CalculatorResult("subtraction", a, b, 0, False, str(e))

    def multiply(self, a: float, b: float) -> CalculatorResult:
        try:
            result = a * b
            return CalculatorResult("multiplication", a, b, result, True)
        except Exception as e:
            return CalculatorResult("multiplication", a, b, 0, False, str(e))

    def divide(self, a: float, b: float) -> CalculatorResult:
        try:
            if b == 0:
                return CalculatorResult("division", a, b, 0, False, "Division by zero")
            result = a / b
            return CalculatorResult("division", a, b, result, True)
        except Exception as e:
            return CalculatorResult("division", a, b, 0, False, str(e))


class ListFilterUseCase:
    """Exercise 2: Filter list for even numbers"""

    def filter_even_numbers(self, numbers: List[int]) -> FilterResult:
        even_numbers = []
        for num in numbers:
            if num % 2 == 0:
                even_numbers.append(num)

        return FilterResult(
            original_list=numbers.copy(),
            filtered_list=even_numbers,
            filter_criteria="even numbers only"
        )


class TemperatureConversionUseCase:
    """Exercise 3: Convert Celsius to Fahrenheit using map and lambda"""

    def convert_celsius_to_fahrenheit(self, celsius_temps: List[float]) -> TemperatureConversion:
        fahrenheit_temps = list(map(lambda c: (c * 9/5) + 32, celsius_temps))

        return TemperatureConversion(
            celsius_values=celsius_temps.copy(),
            fahrenheit_values=fahrenheit_temps
        )


class GradingSystemUseCase:
    """Exercise 4: Convert numeric grades to letter grades"""

    def convert_grades_to_letters(self, numeric_grades: List[float]) -> GradeConversion:
        def get_letter_grade(score: float) -> str:
            if score >= 90:
                return "A"
            elif score >= 80:
                return "B"
            elif score >= 70:
                return "C"
            elif score >= 60:
                return "D"
            else:
                return "F"

        letter_grades = [get_letter_grade(grade) for grade in numeric_grades]
        scale = {
            "A": "90-100",
            "B": "80-89",
            "C": "70-79",
            "D": "60-69",
            "F": "0-59"
        }

        return GradeConversion(
            numeric_grades=numeric_grades.copy(),
            letter_grades=letter_grades,
            scale_used=scale
        )


class WordCountUseCase:
    """Exercise 5: Count word occurrences in text"""

    def count_words(self, text: str) -> WordCount:
        # Convert to lowercase and remove punctuation
        clean_text = text.lower()
        # Remove punctuation using regex
        clean_text = re.sub(r'[^\w\s]', '', clean_text)

        words = clean_text.split()
        word_frequencies = {}

        for word in words:
            if word:  # Skip empty strings
                word_frequencies[word] = word_frequencies.get(word, 0) + 1

        return WordCount(
            original_text=text,
            word_frequencies=word_frequencies,
            total_words=len(words),
            unique_words=len(word_frequencies)
        )


class SearchUseCase:
    """Exercise 6: Search for element in list without using .index()"""

    def search_element(self, search_list: List, target) -> SearchResult:
        for i in range(len(search_list)):
            if search_list[i] == target:
                return SearchResult(
                    target_element=target,
                    found_index=i,
                    search_list=search_list.copy(),
                    found=True
                )

        return SearchResult(
            target_element=target,
            found_index=-1,
            search_list=search_list.copy(),
            found=False
        )


class ParenthesesValidatorUseCase:
    """Exercise 7: Validate parentheses sequence"""

    def validate_parentheses(self, parentheses_string: str) -> ParenthesesValidation:
        open_count = 0

        for i, char in enumerate(parentheses_string):
            if char == '(':
                open_count += 1
            elif char == ')':
                open_count -= 1
                if open_count < 0:
                    return ParenthesesValidation(
                        input_string=parentheses_string,
                        is_valid=False,
                        error_position=i
                    )

        is_valid = open_count == 0
        return ParenthesesValidation(
            input_string=parentheses_string,
            is_valid=is_valid,
            error_position=None if is_valid else len(parentheses_string)
        )


class CustomSortingUseCase:
    """Exercise 8: Custom sorting of (name, age) tuples"""

    def sort_by_age_then_name(self, people: List[Tuple[str, int]]) -> SortingResult:
        # Sort first by age, then by name (both ascending)
        sorted_people = sorted(people, key=lambda person: (person[1], person[0]))

        return SortingResult(
            original_data=people.copy(),
            sorted_data=sorted_people,
            sorting_criteria="age (ascending), then name (ascending)"
        )


class PasswordGeneratorUseCase:
    """Exercise 9: Generate random password"""

    def generate_password(self, length: int) -> PasswordGeneration:
        if length < 4:
            length = 4  # Minimum length to include all character types

        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"

        # Ensure at least one character from each category
        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits),
            random.choice(symbols)
        ]

        # Fill remaining length with random characters from all categories
        all_chars = lowercase + uppercase + digits + symbols
        for _ in range(length - 4):
            password.append(random.choice(all_chars))

        # Shuffle the password list
        random.shuffle(password)
        final_password = ''.join(password)

        # Check criteria
        criteria_met = {
            "has_lowercase": any(c.islower() for c in final_password),
            "has_uppercase": any(c.isupper() for c in final_password),
            "has_digits": any(c.isdigit() for c in final_password),
            "has_symbols": any(c in symbols for c in final_password),
            "min_length": len(final_password) >= 8
        }

        strength_score = sum(criteria_met.values())

        return PasswordGeneration(
            password=final_password,
            length=len(final_password),
            criteria_met=criteria_met,
            strength_score=strength_score
        )


class PhoneBookUseCase:
    """Exercise 10: Phone book management system"""

    def __init__(self):
        self.phonebook: Dict[str, str] = {}

    def add_contact(self, name: str, phone: str) -> PhoneBookOperation:
        if name in self.phonebook:
            return PhoneBookOperation(
                operation_type="add",
                contact=Contact(name, phone),
                result=False,
                message=f"Contact '{name}' already exists",
                phonebook_size=len(self.phonebook)
            )

        self.phonebook[name] = phone
        return PhoneBookOperation(
            operation_type="add",
            contact=Contact(name, phone),
            result=True,
            message=f"Contact '{name}' added successfully",
            phonebook_size=len(self.phonebook)
        )

    def search_contact(self, name: str) -> PhoneBookOperation:
        if name in self.phonebook:
            return PhoneBookOperation(
                operation_type="search",
                contact=Contact(name, self.phonebook[name]),
                result=True,
                message=f"Contact found: {name} - {self.phonebook[name]}",
                phonebook_size=len(self.phonebook)
            )

        return PhoneBookOperation(
            operation_type="search",
            contact=None,
            result=False,
            message=f"Contact '{name}' not found",
            phonebook_size=len(self.phonebook)
        )

    def delete_contact(self, name: str) -> PhoneBookOperation:
        if name in self.phonebook:
            phone = self.phonebook.pop(name)
            return PhoneBookOperation(
                operation_type="delete",
                contact=Contact(name, phone),
                result=True,
                message=f"Contact '{name}' deleted successfully",
                phonebook_size=len(self.phonebook)
            )

        return PhoneBookOperation(
            operation_type="delete",
            contact=None,
            result=False,
            message=f"Contact '{name}' not found",
            phonebook_size=len(self.phonebook)
        )

    def list_all_contacts(self) -> List[Contact]:
        return [Contact(name, phone) for name, phone in sorted(self.phonebook.items())]

    def get_phonebook_size(self) -> int:
        return len(self.phonebook)