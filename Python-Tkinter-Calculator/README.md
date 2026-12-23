# 🧮 Python Tkinter Calculator

A simple desktop calculator application developed using **Python and Tkinter**.

This project demonstrates how Python can be used to build graphical user interfaces (GUIs), handle user interactions, and perform mathematical calculations.

## 📌 Problem Statement

Traditional command-line calculators require users to enter mathematical expressions through the terminal.

The objective of this project is to develop a user-friendly calculator with a graphical interface that allows users to perform mathematical operations using clickable buttons.

The application should:

- Provide an easy-to-use graphical interface.
- Perform basic arithmetic operations.
- Support decimal calculations.
- Handle invalid mathematical operations.
- Display results clearly.
- Respond to user interactions.

## 💡 Proposed Solution

The solution is to build a desktop calculator using Python's Tkinter library.

Tkinter provides GUI components such as buttons, labels, and frames.

The calculator uses an event-driven approach where each button executes a specific function when clicked.

### How the Solution Works

1. Tkinter creates the calculator window.
2. A two-dimensional list defines the button layout.
3. Nested loops generate the calculator buttons.
4. Each button is connected to a function.
5. The program stores operands and mathematical operators.
6. Python performs the requested calculation.
7. The calculated result is displayed on the screen.

## ✨ Features

### Basic Arithmetic
- Addition (+)
- Subtraction (-)
- Multiplication (×)
- Division (÷)

### Additional Operations
- Percentage (%)
- Square Root (√)
- Positive/Negative Conversion (+/-)
- Decimal Calculations
- Clear All (AC)

### User Interface
- Dark-themed calculator
- Color-coded buttons
- Responsive button interactions
- Centered application window

### Error Handling
- Division by zero
- Square root of negative numbers
- Invalid mathematical operations

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| Tkinter | Graphical user interface |
| Math Module | Mathematical calculations |
| Git | Version control |
| GitHub | Source code hosting |

## 📂 Project Structure

```text
Python-Tkinter-Calculator/
│
├── Calculator.py
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Clone the Repository

```bash
git clone https://github.com/abhisheksinghml85-stack/Python-Development.git
```

### Step 3: Navigate to the Project

```bash
cd Python-Development/Python-Tkinter-Calculator
```

### Step 4: Run the Calculator

```bash
python Calculator.py
```

On Windows, you can also use:

```bash
py Calculator.py
```

Tkinter is included with most standard Python installations, so no additional packages are normally required.

## 🧠 Core Implementation

### 1. Creating the GUI

The main application window is created using Tkinter.

```python
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)
```

### 2. Defining Calculator Buttons

A nested list stores the calculator's button layout.

```python
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]
```

This approach makes the layout easier to manage and modify.

### 3. Generating Buttons Dynamically

Nested loops create the buttons automatically.

```python
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
```

This avoids writing separate code for every button.

### 4. Handling Button Clicks

Each button is connected to a function using a lambda expression.

```python
command=lambda value=value: button_clicked(value)
```

When a button is clicked, its value is passed to the function.

### 5. Performing Calculations

The application stores:

- First operand (A)
- Second operand (B)
- Selected operator

For example:

```text
Input: 25 + 15

A = 25
Operator = +
B = 15

Result = 40
```

The calculator converts input strings into numbers before performing mathematical operations.

## 🧪 Example Test Cases

| Input | Expected Output |
|-------|-----------------|
| 25 + 15 | 40 |
| 100 - 45 | 55 |
| 12 × 5 | 60 |
| 100 ÷ 4 | 25 |
| √81 | 9 |
| 50 % | 0.5 |
| 0 ÷ 0 | Error |

## 📚 Concepts Learned

Through this project, I practiced:

- Python programming
- Tkinter GUI development
- Event-driven programming
- Functions and callbacks
- Lambda expressions
- Nested lists and loops
- Conditional statements
- Global variables
- Exception handling
- GUI layout management

## 🚀 Future Improvements

- [ ] Keyboard input support
- [ ] Calculation history
- [ ] Scientific calculator
- [ ] Unit converter
- [ ] Currency converter
- [ ] Light/Dark theme switching
- [ ] Improved user interface
- [ ] Windows executable version

## 🎯 Project Objective

The main objective of this project is to strengthen Python fundamentals while gaining practical experience in GUI development.

The project can be extended into a multi-functional desktop calculator with additional mathematical and financial features.

---

## 👨‍💻 Author

**Abhishek**

GitHub: [abhisheksinghml85-stack](https://github.com/abhisheksinghml85-stack)

---

⭐ If you find this project useful, consider giving it a star!
