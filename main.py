#!/usr/bin/env python3
"""
Workshop 2: Python Programming
Subroutines, Control Structures, Arrays and Lists

This program implements 10 comprehensive programming exercises:

1. Basic Calculator: Functions for arithmetic operations (add, subtract, multiply, divide)
2. List Filtering: Filter even numbers using loops and conditionals
3. Temperature Conversion: Use map and lambda to convert Celsius to Fahrenheit
4. Grading System: Convert numeric grades to letter grades (A, B, C, D, F)
5. Word Counting: Count word occurrences in text, ignoring case and punctuation
6. Element Search: Search for elements in list without using .index()
7. Parentheses Validation: Validate parentheses sequences for correctness
8. Custom Sorting: Sort (name, age) tuples by age then name
9. Password Generator: Generate random passwords with specified criteria
10. Phone Book Management: Add, search, delete, and list contacts

Features an integrated menu system that allows users to select and run any exercise
individually or run all exercises in demonstration mode.

Author: Student
Architecture: Clean Architecture with proper layer separation
"""

import sys
from pathlib import Path

# Add the current directory to the Python path for imports
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# Import the controller using absolute imports
from presentation.controllers.workshop_controller import WorkshopController


def main():
    """
    Main function that runs the workshop demonstration.

    Provides an interactive menu system where users can:
    - Run individual exercises (1-10)
    - Exit the program
    - Experience comprehensive Python programming concepts
    """

    print("🎓 WORKSHOP 2: PYTHON PROGRAMMING")
    print("Universidad Tecnológica de Pereira")
    print("=" * 70)
    print("📚 Focus Areas:")
    print("   • Subroutines and Functions")
    print("   • Control Structures (loops, conditionals)")
    print("   • Arrays and Lists processing")
    print("   • Data structures (dictionaries, tuples)")
    print("   • Input validation and error handling")
    print("=" * 70)

    try:
        # Initialize the main controller
        controller = WorkshopController()

        # Run the interactive menu system
        controller.run_interactive_menu()

    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user.")
        sys.exit(0)

    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please ensure all dependencies are installed:")
        print("  - Python 3.11+")
        print("  - All required packages from pyproject.toml")
        sys.exit(1)


def run_demonstration_mode():
    """
    Alternative function to run all exercises in demonstration mode.
    Useful for showcasing all workshop capabilities.
    """
    print("🚀 DEMONSTRATION MODE")
    print("Running all 10 exercises in sequence...")

    try:
        controller = WorkshopController()
        controller.run_all_exercises()

    except KeyboardInterrupt:
        print("\n\n👋 Demonstration interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error in demonstration: {e}")


if __name__ == "__main__":
    """
    Entry point of the program.

    Supports two modes:
    - Default: Interactive menu system
    - --demo: Run all exercises in demonstration mode
    """

    # Check if running in demonstration mode
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demonstration_mode()
    else:
        main()