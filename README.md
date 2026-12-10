# Mini-Calculator

A Python GUI calculator built with Tkinter that supports basic arithmetic operations with input validation and exception handling.

---

## Features

- Graphical user interface built with **Tkinter**
- Supports all four basic arithmetic operations: `+`, `-`, `*`, `/`
- Handles **multiple operands** in a single expression (e.g., `5+10+3`)
- Handles **mixed operations** using Python's `eval` (e.g., `10+5*2-3`)
- **Exception handling** for invalid inputs (non-numeric values)
- **Back button** to reset and perform a new calculation

---

## Project Structure

```
Mini-Calculator/
├── calculator.py   # Main application file
├── .gitignore
└── README.md
```

---

## Graphical User Interface representation

<img width="468" height="605" alt="image" src="https://github.com/user-attachments/assets/939a4a13-e6a4-4178-9f02-04fe920cf253" />


## Requirements

- Python 3.14
- Tkinter (included in the Python standard library)

No external packages need to be installed.

---

## How to Run

```bash
python calculator.py
```

---

## How to Use

1. The calculator window opens with a prompt: *"What do you want to calculate? Example: 5+10"*
2. Type an arithmetic expression in the input field.
3. Click **Calculate** to see the result.
4. Click **Back** to return and enter a new expression.

### Supported Input Examples

| Input       | Result |
|-------------|--------|
| `5+10`      | 15     |
| `20-8`      | 12     |
| `6*7`       | 42     |
| `100/4`     | 25.0   |
| `10+5*2-3`  | 17     |
| `5+10+5`    | 20     |

---

## Functions

| Function         | Description                                      |
|------------------|--------------------------------------------------|
| `add(*args)`     | Returns the sum of all arguments                 |
| `subtract(*args)`| Subtracts arguments left to right                |
| `multiply(*args)`| Multiplies arguments left to right               |
| `divide(*args)`  | Divides arguments left to right                  |
| `multiple_opr()` | Evaluates mixed-operator expressions via `eval`  |
| `calculate()`    | Reads input, routes to the correct function,     |
|                  | displays result.                                 |
| `back()`         | Resets the UI for a new calculation              |

---

## Error Handling

If the input contains non-numeric characters or an invalid expression, the calculator displays:

```
Invalid Input. Type numbers..
```

---

## Testing

The model was tested against **6 cases**:

1. Addition with two numbers
2. Subtraction with two numbers
3. Multiplication with two numbers
4. Division with two numbers
5. Mixed-operator expression
6. Multiple-operands

---

## Author

**sowmii7** — https://github.com/sowmii7

