import tkinter
import math

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#286C38"
color_orange = "#E68F0D"
color_white = "white"


window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)
window.configure(background=color_black)


A = "0"
B = None
operator = None
new_number = True


def clear_all():
    global A, B, operator, new_number

    A = "0"
    B = None
    operator = None
    new_number = True


def remove_zero_decimal(num):
    if not math.isfinite(num):
        return "Error"

    if num % 1 == 0:
        num = int(num)

    return str(num)


def calculate():
    global A, B, operator, new_number

    if operator is None:
        return

    try:
        B = label["text"]

        numA = float(A)
        numB = float(B)

        if operator == "+":
            result = numA + numB

        elif operator == "-":
            result = numA - numB

        elif operator == "×":
            result = numA * numB

        elif operator == "÷":
            if numB == 0:
                label["text"] = "Error"
                clear_all()
                return

            result = numA / numB

        else:
            return

        label["text"] = remove_zero_decimal(result)
        clear_all()

    except (ValueError, OverflowError, ZeroDivisionError):
        label["text"] = "Error"
        clear_all()


def button_clicked(value):
    global A, B, operator, new_number

    if value == "AC":
        clear_all()
        label["text"] = "0"
        return

    if label["text"] == "Error":
        clear_all()
        label["text"] = "0"

    if value == "=":
        calculate()
        return

    elif value in ["+", "-", "×", "÷"]:

        if operator is not None and not new_number:
            calculate()

        A = label["text"]
        operator = value
        new_number = True
        return

    elif value == "+/-":
        result = float(label["text"]) * -1
        label["text"] = remove_zero_decimal(result)
        return

    elif value == "%":
        result = float(label["text"]) / 100
        label["text"] = remove_zero_decimal(result)
        return

    elif value == "√":
        num = float(label["text"])

        if num < 0:
            label["text"] = "Error"
            clear_all()
        else:
            label["text"] = remove_zero_decimal(math.sqrt(num))

        return

    elif value == ".":

        if new_number:
            label["text"] = "0."
            new_number = False

        elif "." not in label["text"]:
            label["text"] += "."

    elif value in "0123456789":

        if new_number:
            label["text"] = value
            new_number = False

        elif label["text"] == "0":
            label["text"] = value

        else:
            label["text"] += value


frame = tkinter.Frame(window, background=color_black)

label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=color_black,
    foreground=color_white,
    anchor="e",
    width=column_count
)

label.grid(
    row=0,
    column=0,
    columnspan=column_count,
    sticky="we"
)


for row in range(row_count):

    for column in range(column_count):

        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 30),
            width=column_count - 1,
            height=1,
            borderwidth=0,
            command=lambda value=value: button_clicked(value)
        )

        if value in top_symbols:
            button.config(
                foreground=color_black,
                background=color_light_gray
            )

        elif value in right_symbols:
            button.config(
                foreground=color_white,
                background=color_orange
            )

        else:
            button.config(
                foreground=color_white,
                background=color_dark_gray
            )

        button.grid(
            row=row + 1,
            column=column,
            padx=1,
            pady=1,
            sticky="nsew"
        )


frame.pack(padx=5, pady=5)


# Center the calculator window

window.update_idletasks()

window_width = window.winfo_width()
window_height = window.winfo_height()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width - window_width) / 2)
window_y = int((screen_height - window_height) / 2)

window.geometry(
    f"{window_width}x{window_height}+{window_x}+{window_y}"
)


window.mainloop()