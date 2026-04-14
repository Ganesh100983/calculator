# Calculator

A simple command-line calculator written in Python.

## Features
- Basic arithmetic operations: addition, subtraction, multiplication, division.
- Supports parentheses for grouping.
- Handles floating point numbers.
- Graceful error handling for division by zero and invalid input.

## Installation

```bash
# Clone the repository
git clone https://github.com/Ganesh100983/calculator.git
cd calculator

# (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies (if any)
pip install -r requirements.txt
```

## Usage

```bash
python calculator.py
```

You will be prompted to enter an expression:

```
Enter expression: (2 + 3) * 4
Result: 20
```

## Running Tests

```bash
python -m unittest discover tests
```

## Contributing

Feel free to open issues or pull requests. Please follow the existing coding style.

## License

MIT License.
