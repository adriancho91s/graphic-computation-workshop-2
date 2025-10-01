# 🐍 Workshop 2: Python Programming - Subroutines, Control Structures, Arrays and Lists

📚 Comprehensive workshop focused on fundamental Python programming concepts including functions, control structures, data processing, and interactive menu systems.

## 🏗️ Project Structure
```
workshop-2/
├── 🧠 domain/              # Business logic
│   ├── entities/           # Data structures and models
│   └── use_cases/          # 10 programming exercises
├── 🔧 infrastructure/      # External dependencies
│   └── adapters/           # Input/Output handling
├── 🎨 presentation/        # User interface
│   └── controllers/        # Interactive menu system
├── 🧪 tests/              # Unit tests
├── 📋 pyproject.toml      # Poetry configuration
└── 🚀 main.py            # Entry point
```

## ✨ Features

### 🧮 Exercise 1: Basic Calculator
- ➕ Addition with two operands
- ➖ Subtraction with validation
- ✖️ Multiplication operations
- ➗ Division with zero-check protection

### 🔢 Exercise 2: List Filtering
- 📊 Filter even numbers from integer lists
- 🔄 Loop-based processing with conditionals
- 📋 Original and filtered data comparison

### 🌡️ Exercise 3: Temperature Conversion
- 🌡️ Celsius to Fahrenheit conversion
- 🗺️ Uses map() and lambda functions
- 📈 Batch processing of temperature lists

### 📚 Exercise 4: Grading System
- 🎯 Numeric to letter grade conversion (A, B, C, D, F)
- 📊 Customizable grading scale
- 🎓 Educational range mapping

### 📝 Exercise 5: Word Counting
- 🔍 Text analysis and word frequency counting
- 🔤 Case-insensitive processing
- 🚫 Punctuation removal and cleaning

### 🔍 Exercise 6: Element Search
- 🎯 Linear search implementation without .index()
- 📋 Multi-type element support (int, float, string)
- 💯 Index return or -1 for not found

### 🔤 Exercise 7: Parentheses Validation
- ✅ Validates parentheses sequence correctness
- 🔍 Error position detection
- ⚖️ Balance checking algorithm

### 📊 Exercise 8: Custom Sorting
- 👥 Sort (name, age) tuples by age then name
- 📈 Ascending order for both criteria
- 🔄 Original and sorted data comparison

### 🔐 Exercise 9: Password Generator
- 🎲 Random password generation with customizable length
- 🔒 Multiple character types (uppercase, lowercase, digits, symbols)
- 💪 Strength scoring system
- ✅ Criteria validation checking

### 📞 Exercise 10: Phone Book Management
- ➕ Add new contacts with duplicate prevention
- 🔍 Search contacts by name
- 🗑️ Delete existing contacts
- 📋 List all contacts alphabetically
- 📊 Dynamic size tracking

## 📦 Installation

### 📋 Prerequisites
- 🐍 Python 3.11+
- 📝 Poetry

### ⚙️ Setup
```bash
cd workshop-2
poetry install
```

## 🚀 Usage

### 🎮 Interactive Mode (Default)
```bash
poetry run python main.py
```

### 🎯 Demonstration Mode
```bash
poetry run python main.py --demo
```

## 🧪 Testing

### 🔍 Run Tests
```bash
poetry run pytest
```

### 🎨 Code Quality
```bash
# Code formatting
poetry run black .

# Linting
poetry run flake8

# Type checking
poetry run mypy .
```

## 🎓 Key Concepts Demonstrated

- 🔧 **Function Definition and Usage**: Creating reusable functions with parameters and return values
- 🔄 **Control Structures**: Implementing loops, conditionals, and branching logic
- 📊 **Data Processing**: Working with lists, dictionaries, tuples, and various data types
- 🎯 **Input Validation**: Robust user input handling with error checking
- 🏗️ **Clean Architecture**: Proper separation of concerns across domain, infrastructure, and presentation layers
- 🎭 **Interactive Systems**: Menu-driven applications with user-friendly interfaces
- 🔍 **Algorithm Implementation**: Search, sort, validation, and generation algorithms
- 📝 **Text Processing**: String manipulation, parsing, and analysis techniques
- 🎲 **Random Generation**: Pseudorandom number generation for password creation
- 💾 **Data Structures**: Efficient use of Python's built-in data structures

## 📚 Dependencies

- 🔢 **numpy**: Mathematical operations and array manipulations
- 📊 **matplotlib**: Visualization capabilities (prepared for future enhancements)
- 🧪 **pytest**: Unit testing framework
- 🎨 **black**: Code formatting
- 🔍 **flake8**: Code linting
- 🏷️ **mypy**: Static type checking

## 🎯 Learning Objectives

### 🎪 Primary Skills
- ✅ Master Python function definition and implementation
- ✅ Apply control structures to solve varied programming problems
- ✅ Process and manipulate different data structures effectively
- ✅ Implement robust input validation and error handling

### 🌟 Advanced Concepts
- 🏗️ **Clean Architecture**: Understanding layer separation and dependency inversion
- 🎨 **Code Quality**: Writing clean, maintainable, and well-documented code
- 🔄 **Functional Programming**: Using map, lambda, and higher-order functions
- 🎭 **User Experience**: Creating intuitive command-line interfaces

## 🤝 Contributing

Want to extend this workshop? Here are some ideas:

### 🚀 Potential Enhancements
- 📊 Add matplotlib visualizations for data analysis exercises
- 🌐 Implement file I/O operations for data persistence
- 🧪 Add more comprehensive unit tests
- 🎨 Create a graphical user interface option
- 📈 Add performance benchmarking for algorithms

### 📝 Guidelines
1. Follow the existing clean architecture patterns
2. Maintain comprehensive type hints
3. Add appropriate error handling
4. Include docstrings for all functions
5. Follow PEP 8 style guidelines

## 📄 License

🎓 Educational use for learning Python programming fundamentals and software engineering best practices.