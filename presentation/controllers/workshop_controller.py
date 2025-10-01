"""
Presentation controller for Workshop 2: Python Programming.
Handles user interaction and coordinates the execution of all 10 exercises.
"""

import sys
from typing import Optional
from domain.use_cases.programming_exercises import (
    CalculatorUseCase,
    ListFilterUseCase,
    TemperatureConversionUseCase,
    GradingSystemUseCase,
    WordCountUseCase,
    SearchUseCase,
    ParenthesesValidatorUseCase,
    CustomSortingUseCase,
    PasswordGeneratorUseCase,
    PhoneBookUseCase,
)
from infrastructure.adapters.input_output import ConsoleInputAdapter, ConsoleOutputAdapter


class WorkshopController:
    """
    Main controller for Workshop 2: Python Programming.

    Coordinates the execution of all 10 programming exercises:
    1. Basic Calculator
    2. List Filtering (Even Numbers)
    3. Temperature Conversion (Celsius to Fahrenheit)
    4. Grading System (Numeric to Letter)
    5. Word Counting
    6. Element Search
    7. Parentheses Validation
    8. Custom Sorting
    9. Password Generation
    10. Phone Book Management
    """

    def __init__(self):
        # Initialize infrastructure adapters
        self.input_adapter = ConsoleInputAdapter()
        self.output_adapter = ConsoleOutputAdapter()

        # Initialize use cases
        self.calculator = CalculatorUseCase()
        self.list_filter = ListFilterUseCase()
        self.temperature_converter = TemperatureConversionUseCase()
        self.grading_system = GradingSystemUseCase()
        self.word_counter = WordCountUseCase()
        self.searcher = SearchUseCase()
        self.parentheses_validator = ParenthesesValidatorUseCase()
        self.custom_sorter = CustomSortingUseCase()
        self.password_generator = PasswordGeneratorUseCase()
        self.phonebook = PhoneBookUseCase()

    def show_main_menu(self) -> None:
        """Display the main menu options"""
        self.output_adapter.print_header("WORKSHOP 2: PYTHON PROGRAMMING", "=", 70)
        print("🐍 Subroutines, Control Structures, Arrays and Lists")
        print("\n📋 Choose an exercise to run:")
        print()
        print("1️⃣   Basic Calculator Operations")
        print("2️⃣   Filter List for Even Numbers")
        print("3️⃣   Convert Celsius to Fahrenheit")
        print("4️⃣   Grading System (Numeric to Letter)")
        print("5️⃣   Word Count in Text")
        print("6️⃣   Search Element in List")
        print("7️⃣   Validate Parentheses Sequence")
        print("8️⃣   Custom Sorting (Name, Age)")
        print("9️⃣   Random Password Generator")
        print("🔟  Phone Book Management")
        print("1️⃣1️⃣  Exit Program")
        print("\n" + "=" * 70)

    def run_exercise_1(self) -> None:
        """Exercise 1: Basic Calculator"""
        self.output_adapter.print_header("EXERCISE 1: BASIC CALCULATOR", "🧮", 60)

        print("Available operations:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (×)")
        print("4. Division (÷)")

        operation = self.input_adapter.get_int_input(
            "\n🔢 Choose operation (1-4): ", 1, 4
        )

        num1 = self.input_adapter.get_float_input("📊 Enter first number: ")
        num2 = self.input_adapter.get_float_input(
            "📊 Enter second number: ",
            allow_zero=(operation != 4)  # Don't allow zero for division
        )

        if operation == 1:
            result = self.calculator.add(num1, num2)
            op_symbol = "+"
        elif operation == 2:
            result = self.calculator.subtract(num1, num2)
            op_symbol = "-"
        elif operation == 3:
            result = self.calculator.multiply(num1, num2)
            op_symbol = "×"
        else:  # operation == 4
            result = self.calculator.divide(num1, num2)
            op_symbol = "÷"

        if result.success:
            self.output_adapter.print_success(f"Calculation completed!")
            self.output_adapter.print_result(
                "Result",
                f"{result.operand1} {op_symbol} {result.operand2} = {result.result}"
            )
        else:
            self.output_adapter.print_error(f"Error: {result.error_message}")

    def run_exercise_2(self) -> None:
        """Exercise 2: Filter Even Numbers"""
        self.output_adapter.print_header("EXERCISE 2: FILTER EVEN NUMBERS", "🔢", 60)

        numbers = self.input_adapter.get_number_list(
            "📝 Enter integers separated by spaces: "
        )

        result = self.list_filter.filter_even_numbers(numbers)

        self.output_adapter.print_result("Original List", str(result.original_list))
        self.output_adapter.print_result("Even Numbers", str(result.filtered_list))
        self.output_adapter.print_result(
            "Filter Applied", result.filter_criteria
        )
        self.output_adapter.print_info(
            f"Found {len(result.filtered_list)} even numbers out of {len(result.original_list)} total numbers"
        )

    def run_exercise_3(self) -> None:
        """Exercise 3: Temperature Conversion"""
        self.output_adapter.print_header("EXERCISE 3: CELSIUS TO FAHRENHEIT", "🌡️", 60)

        celsius_temps = self.input_adapter.get_float_list(
            "🌡️  Enter temperatures in Celsius separated by spaces: "
        )

        result = self.temperature_converter.convert_celsius_to_fahrenheit(celsius_temps)

        print(f"\n📊 Temperature Conversion Results:")
        print(f"   Formula used: {result.formula_used}")
        print()
        for celsius, fahrenheit in zip(result.celsius_values, result.fahrenheit_values):
            print(f"   {celsius}°C → {fahrenheit:.2f}°F")

    def run_exercise_4(self) -> None:
        """Exercise 4: Grading System"""
        self.output_adapter.print_header("EXERCISE 4: GRADING SYSTEM", "📚", 60)

        grades = self.input_adapter.get_float_list(
            "📝 Enter numeric grades (0-100) separated by spaces: "
        )

        result = self.grading_system.convert_grades_to_letters(grades)

        print(f"\n📊 Grade Conversion Results:")
        print(f"   Scale used:")
        for letter, range_str in result.scale_used.items():
            print(f"     {letter}: {range_str}")

        print(f"\n   Conversions:")
        for numeric, letter in zip(result.numeric_grades, result.letter_grades):
            print(f"     {numeric} → {letter}")

    def run_exercise_5(self) -> None:
        """Exercise 5: Word Count"""
        self.output_adapter.print_header("EXERCISE 5: WORD COUNT", "📝", 60)

        text = self.input_adapter.get_string_input(
            "📖 Enter text to analyze: "
        )

        result = self.word_counter.count_words(text)

        print(f"\n📊 Word Count Analysis:")
        print(f"   Original text: \"{result.original_text}\"")
        print(f"   Total words: {result.total_words}")
        print(f"   Unique words: {result.unique_words}")

        self.output_adapter.print_dictionary(
            result.word_frequencies,
            "Word Frequencies"
        )

    def run_exercise_6(self) -> None:
        """Exercise 6: Element Search"""
        self.output_adapter.print_header("EXERCISE 6: ELEMENT SEARCH", "🔍", 60)

        elements, target = self.input_adapter.get_search_list(
            "🔍 Create a list to search in:"
        )

        result = self.searcher.search_element(elements, target)

        print(f"\n📊 Search Results:")
        print(f"   List: {result.search_list}")
        print(f"   Target: {result.target_element}")

        if result.found:
            self.output_adapter.print_success(
                f"Element found at index {result.found_index}"
            )
        else:
            self.output_adapter.print_error(
                f"Element not found (returned -1)"
            )

    def run_exercise_7(self) -> None:
        """Exercise 7: Parentheses Validation"""
        self.output_adapter.print_header("EXERCISE 7: PARENTHESES VALIDATION", "🔤", 60)

        parentheses = self.input_adapter.get_string_input(
            "🔤 Enter parentheses sequence (only '(' and ')'): "
        )

        result = self.parentheses_validator.validate_parentheses(parentheses)

        print(f"\n📊 Validation Results:")
        print(f"   Input: \"{result.input_string}\"")

        if result.is_valid:
            self.output_adapter.print_success("Valid parentheses sequence!")
        else:
            self.output_adapter.print_error("Invalid parentheses sequence!")
            if result.error_position is not None:
                print(f"   Error at position: {result.error_position}")

    def run_exercise_8(self) -> None:
        """Exercise 8: Custom Sorting"""
        self.output_adapter.print_header("EXERCISE 8: CUSTOM SORTING", "📊", 60)

        people = self.input_adapter.get_people_list(
            "📝 Enter people data (name and age):"
        )

        if not people:
            self.output_adapter.print_error("No people data entered.")
            return

        result = self.custom_sorter.sort_by_age_then_name(people)

        print(f"\n📊 Sorting Results:")
        print(f"   Criteria: {result.sorting_criteria}")

        print(f"\n   Original data:")
        for name, age in result.original_data:
            print(f"     {name}, {age} years old")

        print(f"\n   Sorted data:")
        for name, age in result.sorted_data:
            print(f"     {name}, {age} years old")

    def run_exercise_9(self) -> None:
        """Exercise 9: Password Generator"""
        self.output_adapter.print_header("EXERCISE 9: PASSWORD GENERATOR", "🔐", 60)

        length = self.input_adapter.get_int_input(
            "🔢 Enter password length (minimum 4): ", min_value=4
        )

        result = self.password_generator.generate_password(length)

        print(f"\n🔐 Generated Password:")
        print(f"   Password: {result.password}")
        print(f"   Length: {result.length}")
        print(f"   Strength Score: {result.strength_score}/5")

        print(f"\n   Criteria Met:")
        criteria_names = {
            "has_lowercase": "Lowercase letters",
            "has_uppercase": "Uppercase letters",
            "has_digits": "Digits",
            "has_symbols": "Symbols",
            "min_length": "Minimum length (8+)"
        }

        for key, value in result.criteria_met.items():
            status = "✅" if value else "❌"
            print(f"     {status} {criteria_names[key]}")

    def run_exercise_10(self) -> None:
        """Exercise 10: Phone Book Management"""
        self.output_adapter.print_header("EXERCISE 10: PHONE BOOK MANAGEMENT", "📞", 60)

        while True:
            print("\n📞 Phone Book Operations:")
            print("1. Add Contact")
            print("2. Search Contact")
            print("3. Delete Contact")
            print("4. List All Contacts")
            print("5. Return to Main Menu")

            choice = self.input_adapter.get_int_input(
                "\n🔢 Choose operation (1-5): ", 1, 5
            )

            if choice == 1:
                name = self.input_adapter.get_string_input("👤 Enter name: ")
                phone = self.input_adapter.get_string_input("📱 Enter phone: ")
                result = self.phonebook.add_contact(name, phone)

                if result.result:
                    self.output_adapter.print_success(result.message)
                else:
                    self.output_adapter.print_error(result.message)

            elif choice == 2:
                name = self.input_adapter.get_string_input("🔍 Enter name to search: ")
                result = self.phonebook.search_contact(name)

                if result.result:
                    self.output_adapter.print_success(result.message)
                else:
                    self.output_adapter.print_error(result.message)

            elif choice == 3:
                name = self.input_adapter.get_string_input("🗑️  Enter name to delete: ")
                result = self.phonebook.delete_contact(name)

                if result.result:
                    self.output_adapter.print_success(result.message)
                else:
                    self.output_adapter.print_error(result.message)

            elif choice == 4:
                contacts = self.phonebook.list_all_contacts()
                if contacts:
                    self.output_adapter.print_list(
                        [str(contact) for contact in contacts],
                        f"All Contacts ({len(contacts)} total)"
                    )
                else:
                    self.output_adapter.print_info("Phone book is empty.")

            elif choice == 5:
                break

            print(f"\n📊 Current phone book size: {self.phonebook.get_phonebook_size()}")
            self.output_adapter.wait_for_enter()

    def run_interactive_menu(self) -> None:
        """Run the interactive menu system"""
        while True:
            try:
                self.show_main_menu()

                choice = self.input_adapter.get_int_input(
                    "🎯 Enter your choice (1-11): ", 1, 11
                )

                if choice == 1:
                    self.run_exercise_1()
                elif choice == 2:
                    self.run_exercise_2()
                elif choice == 3:
                    self.run_exercise_3()
                elif choice == 4:
                    self.run_exercise_4()
                elif choice == 5:
                    self.run_exercise_5()
                elif choice == 6:
                    self.run_exercise_6()
                elif choice == 7:
                    self.run_exercise_7()
                elif choice == 8:
                    self.run_exercise_8()
                elif choice == 9:
                    self.run_exercise_9()
                elif choice == 10:
                    self.run_exercise_10()
                elif choice == 11:
                    self.output_adapter.print_success("Thank you for using Workshop 2!")
                    print("👋 Goodbye!")
                    sys.exit(0)

                self.output_adapter.wait_for_enter("Press Enter to return to main menu...")

            except KeyboardInterrupt:
                print("\n\n👋 Program interrupted by user. Goodbye!")
                sys.exit(0)
            except Exception as e:
                self.output_adapter.print_error(f"Unexpected error: {e}")
                self.output_adapter.wait_for_enter()

    def run_all_exercises(self) -> None:
        """Run all exercises in sequence for demonstration"""
        self.output_adapter.print_header("RUNNING ALL EXERCISES - DEMONSTRATION MODE", "🚀", 70)

        print("🎯 This will run all 10 exercises with sample data.")
        print("📝 You can interact with each exercise or press Ctrl+C to skip.")

        self.output_adapter.wait_for_enter("Press Enter to start...")

        exercises = [
            ("Basic Calculator", self.run_exercise_1),
            ("Filter Even Numbers", self.run_exercise_2),
            ("Temperature Conversion", self.run_exercise_3),
            ("Grading System", self.run_exercise_4),
            ("Word Count", self.run_exercise_5),
            ("Element Search", self.run_exercise_6),
            ("Parentheses Validation", self.run_exercise_7),
            ("Custom Sorting", self.run_exercise_8),
            ("Password Generator", self.run_exercise_9),
            ("Phone Book Management", self.run_exercise_10),
        ]

        for i, (name, exercise_func) in enumerate(exercises, 1):
            try:
                print(f"\n{'='*70}")
                print(f"🎯 EXERCISE {i}/10: {name.upper()}")
                print(f"{'='*70}")

                exercise_func()

                if i < len(exercises):
                    self.output_adapter.wait_for_enter(f"Exercise {i} completed. Press Enter for next exercise...")

            except KeyboardInterrupt:
                print(f"\n⏭️  Skipping Exercise {i}: {name}")
                continue

        self.output_adapter.print_header("ALL EXERCISES COMPLETED! 🎉", "🎉", 70)
        print("✅ You have successfully completed Workshop 2!")
        print("🐍 You've practiced Python programming fundamentals:")
        print("   • Functions and procedures")
        print("   • Control structures")
        print("   • Lists and arrays")
        print("   • Data processing")
        print("   • Input validation")
        print("   • Error handling")