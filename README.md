# Python Mastery Path 🐍

> My personal Python learning journey — from zero to confident.

## Why This Repo?

I started learning Python in January 2024 with zero programming experience. This repo is my playground, my cheatsheet, and my proof that I'm actually learning something. Every script here is something I typed out, broke, debugged, and eventually understood.

I'm not a natural at this — I've had plenty of moments where I stared at the screen for an hour wondering why my code wouldn't work. But that's part of the process, right?

## What's Inside

### 1. Getting Started
- [What is Python](src/getting_started/what_is_python.md) — my notes on why I chose Python
- [Python Syntax](src/getting_started/python_syntax.md) — the basics that confused me at first
- [Variables](src/getting_started/test_variables.py) — where it all began

### 2. Operators
- [Arithmetic Operators](src/operators/test_arithmetic.py) (`+`, `-`, `*`, `/`, `//`, `%`, `**`)
- [Bitwise Operators](src/operators/test_bitwise.py) — this one hurt my brain
- [Assignment Operators](src/operators/test_assigment.py)
- [Comparison Operators](src/operators/test_comparison.py)
- [Logical Operators](src/operators/test_logical.py)
- [Identity Operators](src/operators/test_identity.py) — `is` vs `==` tripped me up
- [Membership Operators](src/operators/test_membership.py)

### 3. Data Types
- [Numbers](src/data_types/test_numbers.py) — ints, floats, and booleans
- [Strings](src/data_types/test_strings.py) — so many string methods to remember
- [Lists](src/data_types/test_lists.py) — my go-to data structure
- [Tuples](src/data_types/test_tuples.py) — immutable lists, why though?
- [Sets](src/data_types/test_sets.py)
- [Dictionaries](src/data_types/test_dictionaries.py) — these are actually awesome
- [Type Casting](src/data_types/test_type_casting.py)

### 4. Control Flow
- [if statements](src/control_flow/test_if.py)
- [for loops](src/control_flow/test_for.py) — and `range()`
- [while loops](src/control_flow/test_while.py)
- [try/except](src/control_flow/test_try.py) — finally learned error handling
- [break](src/control_flow/test_break.py)
- [continue](src/control_flow/test_continue.py)

### 5. Functions
- [Function Definition](src/functions/test_function_definition.py)
- [Variable Scopes](src/functions/test_function_scopes.py) — `global` and `nonlocal` were confusing
- [Default Arguments](src/functions/test_function_default_arguments.py)
- [Keyword Arguments](src/functions/test_function_keyword_arguments.py)
- [Arbitrary Arguments](src/functions/test_function_arbitrary_arguments.py) — `*args` and `**kwargs`
- [Unpacking Arguments](src/functions/test_function_unpacking_arguments.py)
- [Lambda Expressions](src/functions/test_lambda_expressions.py) — still feels weird but useful
- [Documentation Strings](src/functions/test_function_documentation_string.py)
- [Function Annotations](src/functions/test_function_annotations.py)
- [Decorators](src/functions/test_function_decorators.py) — took me a while to understand these

### 6. Classes
- [Class Definition](src/classes/test_class_definition.py)
- [Class Objects](src/classes/test_class_objects.py)
- [Instance Objects](src/classes/test_instance_objects.py)
- [Method Objects](src/classes/test_method_objects.py)
- [Class and Instance Variables](src/classes/test_class_and_instance_variables.py)
- [Inheritance](src/classes/test_inheritance.py)
- [Multiple Inheritance](src/classes/test_multiple_inheritance.py) — MRO still confuses me a bit

### 7. Modules & Packages
- [Modules](src/modules/test_modules.py)
- [Packages](src/modules/test_packages.py)

### 8. Errors & Exceptions
- [Handling Exceptions](src/exceptions/test_handle_exceptions.py)
- [Raising Exceptions](src/exceptions/test_raise_exceptions.py)

### 9. Files
- [Reading and Writing](src/files/test_file_reading.py)
- [File Methods](src/files/test_file_methods.py)

### 10. Additions
- [The `pass` statement](src/additions/test_pass.py)
- [Generators](src/additions/test_generators.py) — `yield` is cool once you get it

### 11. Standard Libraries
- [JSON](src/standard_libraries/test_json.py)
- [Glob](src/standard_libraries/test_glob.py)
- [Regex](src/standard_libraries/test_re.py) — regex is a whole other language
- [Math](src/standard_libraries/test_math.py)
- [Datetime](src/standard_libraries/test_datetime.py)
- [Zlib](src/standard_libraries/test_zlib.py)

### 12. My Additions (Practice & Exploration)
- [Advanced Decorators](src/my_practice/decorators_advanced.py) — my deep dive into decorators
- [Context Managers](src/my_practice/context_managers.py) — learning the `with` statement under the hood
- [Async Basics](src/my_practice/async_basics.py) — my first steps into async programming

## How I Use This

1. Pick a topic I want to learn
2. Read the code and comments
3. Modify things, break them, fix them
4. Run the tests with `pytest` to verify my understanding
5. Add my own notes and examples

## Running the Code

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run a specific test
pytest ./src/data_types/test_lists.py
```

## Timeline

- **Jan 2024**: Started learning — variables, types, operators
- **Feb 2024**: Control flow, functions basics
- **Mar 2024**: Classes, modules, exceptions
- **Apr 2024**: Files, standard libraries
- **May 2024**: Generators, decorators deep dive
- **Jun 2024**: Context managers, async programming

## Notes

This is a living repo. I keep coming back to add notes and fix things when I learn something new that makes the old code make more sense. Learning Python has been one of the best decisions I've made — it opened up a whole new world for me.

---

*Mohamed Solaiman — still learning, still coding*

## Last Updated
June 2024
