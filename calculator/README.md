# Calculator Library

## Description

This is a simple calculator library that can evaluate mathematical expressions. It supports addition, subtraction, multiplication, division, and exponentiation. The library takes a string expression as input and returns the result of the evaluation.

## Installation

No installation is required. Simply copy the files into your project.

## Usage

To use the calculator, import the `Calculator` class from the `pkg.calculator` module and create an instance of the class. Then, call the `evaluate` method with the expression as a string.

```python
from pkg.calculator import Calculator

calculator = Calculator()
result = calculator.evaluate("3 + 5")
print(result)  # Output: 8
```

You can also run the `main.py` file from the command line, passing the expression as an argument:

```bash
python main.py "3 + 5"
```

This will print the result to the console in JSON format.

## Supported Operations

The calculator supports the following operations:

*   Addition (+)
*   Subtraction (-)
*   Multiplication (*)
*   Division (/)
*   Exponentiation (**)

## Error Handling

The calculator raises a `ValueError` if the expression is invalid. This can happen if the expression contains invalid operators, not enough operands, or division by zero.

## Testing

The library includes a suite of unit tests that can be run using the `unittest` module.

To run the tests, execute the `tests.py` file:

```bash
python tests.py
```

## Contributing

Contributions are welcome! Please submit a pull request with your changes.

## License
