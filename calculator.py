import math
import re
from functools import reduce
from tkinter import *


THEME_COLOR = "#375362"

def add(*args):
    return sum(args)

def subtract(*args):
    return reduce(lambda x, y: x - y, args)

def multiply(*args):
   results = args[0]
   for arg in args[1:]:
       results = results * arg
   return results

def divide(*args):
    results = args[0]
    for arg in args[1:]:
        results = results / arg
    return results

def multiple_opr(data):
    return eval(data)


def calculate():
    global back_button_id

    try:


        user_input = user_text.get()

        operators = "+-/*"

        pattern = r'[+-/*]'
        numbers = re.split(pattern, user_input)

        multi = user_input.replace(" ", "")
        number_list = list(map(int, numbers))

        answer = 0

        if any(opt in user_input for opt in operators):
            answer= multiple_opr(multi)

        elif "+" in user_input and not any(opt in user_input for opt in "-/*"):
            answer = add(*number_list)

        elif "-" in user_input and not any(opt in user_input for opt in "+/*"):
            answer = subtract(*number_list)


        elif "*" in user_input and not any(opt in user_input for opt in "+/-"):
            answer = multiply(*number_list)

        elif "/" in user_input and not any(opt in user_input for opt in "+*-"):
            answer = divide(*number_list)

        user_text.destroy()
        get_result.destroy()

        canvas.itemconfig(message, text = "")

        back_button_id = canvas.create_window(150, 150, window = back_button)

        canvas.itemconfig(text, text = answer,font = ("Arial", 20, "italic"),  fill  = THEME_COLOR)

    except ValueError:
        print("Invalid Input. Type numbers..")
        canvas.itemconfig(message, text = "Invalid Input. Type numbers..")



def back():
    global user_text, get_result, back_button_id

    canvas.itemconfig(text, text= "What do you want to calculate? Example: 5+10" , font=("Arial", 20, "italic"), fill=THEME_COLOR)
    user_text = Entry(font=("sanserif", 15, "italic"), width=20, justify="center", bg="#E4EFF0")
    user_text.focus_force()
    canvas.create_window(150, 125, window=user_text)

    get_result = Button(text="Calculate", bg="#d4ffa8", highlightthickness=0, font=("sanserif", 10), command=calculate)
    canvas.create_window(160, 200, window=get_result)

    canvas.delete(back_button_id)
    back_button_id = None



window = Tk()
window.title("CALCULATOR")
window.config(padx=20, pady= 20, bg = THEME_COLOR)

label = Label(window, text="Welcome to the Mini Calculator", font = ("sanserif", 15, "bold"), bg = THEME_COLOR, fg = "white")
label.grid(row=0, column=1)

canvas = Canvas(width=300, height=250, bg = "white")
canvas.grid(row=1, column=0, columnspan = 2, pady = 50)
text = canvas.create_text(150, 50,width = 280, text="What do you want to calculate? Example: 5+10", font = ("Arial", 20, "italic"), fill  = THEME_COLOR)

user_text = Entry(font = ("sanserif", 15, "italic"), width = 20, justify = "center", bg = "#E4EFF0")
user_text.focus_force()
canvas.create_window(150, 125, window = user_text)


get_result = Button(text = "Calculate", bg = "#d4ffa8", highlightthickness=0, font=("sanserif", 10), command = calculate)
canvas.create_window(160, 200, window = get_result)

back_button = Button(text = "Back",bg = "#d4ffa8", highlightthickness=0, font=("sanserif", 10), command = back)

message = canvas.create_text(150, 150, text="", font=("Arial", 10, "italic"),
                                     fill=THEME_COLOR)

window.mainloop()














