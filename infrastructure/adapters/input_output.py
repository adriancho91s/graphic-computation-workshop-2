"""
Infrastructure adapters for input/output operations.
Handles console interaction and data validation.
"""

from typing import List, Tuple, Any, Optional
import sys


class ConsoleInputAdapter:
    """Adapter for console input operations with validation"""

    def get_float_input(self, prompt: str, allow_zero: bool = True) -> float:
        """Get validated float input from user"""
        while True:
            try:
                value = float(input(prompt))
                if not allow_zero and value == 0:
                    print("❌ Zero is not allowed for this operation.")
                    continue
                return value
            except ValueError:
                print("❌ Please enter a valid number.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_int_input(self, prompt: str, min_value: Optional[int] = None, max_value: Optional[int] = None) -> int:
        """Get validated integer input from user"""
        while True:
            try:
                value = int(input(prompt))
                if min_value is not None and value < min_value:
                    print(f"❌ Value must be at least {min_value}.")
                    continue
                if max_value is not None and value > max_value:
                    print(f"❌ Value must be at most {max_value}.")
                    continue
                return value
            except ValueError:
                print("❌ Please enter a valid integer.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_string_input(self, prompt: str, allow_empty: bool = False) -> str:
        """Get validated string input from user"""
        while True:
            try:
                value = input(prompt).strip()
                if not allow_empty and not value:
                    print("❌ Please enter a non-empty value.")
                    continue
                return value
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_number_list(self, prompt: str) -> List[int]:
        """Get a list of integers from user input"""
        while True:
            try:
                input_str = input(prompt).strip()
                if not input_str:
                    print("❌ Please enter at least one number.")
                    continue

                numbers = []
                for num_str in input_str.split():
                    numbers.append(int(num_str))

                if not numbers:
                    print("❌ Please enter at least one number.")
                    continue

                return numbers
            except ValueError:
                print("❌ Please enter valid integers separated by spaces.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_float_list(self, prompt: str) -> List[float]:
        """Get a list of floats from user input"""
        while True:
            try:
                input_str = input(prompt).strip()
                if not input_str:
                    print("❌ Please enter at least one number.")
                    continue

                numbers = []
                for num_str in input_str.split():
                    numbers.append(float(num_str))

                if not numbers:
                    print("❌ Please enter at least one number.")
                    continue

                return numbers
            except ValueError:
                print("❌ Please enter valid numbers separated by spaces.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

    def get_people_list(self, prompt: str) -> List[Tuple[str, int]]:
        """Get a list of (name, age) tuples from user input"""
        people = []
        print(prompt)
        print("📝 Enter each person as: Name Age (e.g., 'John 25')")
        print("📝 Press Enter with empty line when done.")

        while True:
            try:
                line = input("👤 Enter person (or press Enter to finish): ").strip()
                if not line:
                    break

                parts = line.rsplit(' ', 1)  # Split from right to handle names with spaces
                if len(parts) != 2:
                    print("❌ Please enter: Name Age (e.g., 'John 25')")
                    continue

                name, age_str = parts
                age = int(age_str)

                if age < 0:
                    print("❌ Age cannot be negative.")
                    continue

                people.append((name, age))
                print(f"✅ Added: {name}, {age} years old")

            except ValueError:
                print("❌ Please enter a valid age as an integer.")
            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

        return people

    def get_search_list(self, prompt: str) -> Tuple[List[Any], Any]:
        """Get a list and target element for searching"""
        print(prompt)
        elements = []

        print("📝 Enter elements one by one (press Enter with empty line when done):")
        while True:
            try:
                element = input("🔍 Element: ").strip()
                if not element:
                    break

                # Try to convert to number if possible, otherwise keep as string
                try:
                    element = int(element)
                except ValueError:
                    try:
                        element = float(element)
                    except ValueError:
                        pass  # Keep as string

                elements.append(element)
                print(f"✅ Added: {element}")

            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)

        if not elements:
            print("❌ No elements entered.")
            return self.get_search_list(prompt)

        # Get target element
        while True:
            try:
                target_str = input("🎯 Enter target element to search: ").strip()

                # Try to match the type of elements in the list
                target = target_str
                if elements:
                    if isinstance(elements[0], int):
                        try:
                            target = int(target_str)
                        except ValueError:
                            pass
                    elif isinstance(elements[0], float):
                        try:
                            target = float(target_str)
                        except ValueError:
                            pass

                return elements, target

            except KeyboardInterrupt:
                print("\n👋 Operation cancelled by user.")
                sys.exit(0)


class ConsoleOutputAdapter:
    """Adapter for console output operations with formatting"""

    def print_header(self, title: str, char: str = "=", width: int = 60) -> None:
        """Print a formatted header"""
        # Handle emoji characters by using only single-byte characters for formatting
        if len(char.encode('utf-8')) > 1:  # Multi-byte character (like emoji)
            print("\n" + char * width)
            print(f" {title} ".center(width))
            print(char * width)
        else:  # Single-byte character
            print("\n" + char * width)
            print(f" {title} ".center(width, char))
            print(char * width)

    def print_success(self, message: str) -> None:
        """Print success message with emoji"""
        print(f"✅ {message}")

    def print_error(self, message: str) -> None:
        """Print error message with emoji"""
        print(f"❌ {message}")

    def print_info(self, message: str) -> None:
        """Print info message with emoji"""
        print(f"ℹ️  {message}")

    def print_result(self, title: str, content: str) -> None:
        """Print formatted result"""
        print(f"\n🎯 {title}:")
        print(f"   {content}")

    def print_list(self, items: List[Any], title: str = "Results") -> None:
        """Print a formatted list"""
        print(f"\n📋 {title}:")
        for i, item in enumerate(items, 1):
            print(f"   {i}. {item}")

    def print_dictionary(self, data: dict, title: str = "Results") -> None:
        """Print a formatted dictionary"""
        print(f"\n📊 {title}:")
        for key, value in data.items():
            print(f"   {key}: {value}")

    def wait_for_enter(self, message: str = "Press Enter to continue...") -> None:
        """Wait for user to press Enter"""
        try:
            input(f"\n⏸️  {message}")
        except KeyboardInterrupt:
            print("\n👋 Operation cancelled by user.")
            sys.exit(0)

    def clear_screen(self) -> None:
        """Clear console screen (basic implementation)"""
        print("\n" * 50)  # Simple clear by printing newlines