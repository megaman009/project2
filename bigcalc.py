#importing tkinter library
import tkinter as tk
import tkinter.messagebox
from tkinter.constants import SUNKEN

window = tk.Tk()
window.title('My Calci')

frame = tk.Frame(master=window, bg="skyblue", padx=10)
frame.pack()

entry = tk.Entry(master=frame, relief=SUNKEN, borderwidth=3, width=30)
entry.grid(row=0, column=0, columnspan=4, ipady=2, pady=2)

# function to insert numbers/operators into the entry
def myclick(number):
    entry.insert(tk.END, number)

# function to evaluate expression
def equal():
    try:
        y = str(eval(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        tk.messagebox.showerror("Error", "Invalid Input")

# function to clear entry
def clear():
    entry.delete(0, tk.END)

# Buttons for digits and operations
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        button = tk.Button(master=frame, text=text, width=5, command=equal)
    else:
        button = tk.Button(master=frame, text=text, width=5, command=lambda t=text: myclick(t))
    button.grid(row=row, column=col, pady=5)

# Clear button
clear_button = tk.Button(master=frame, text="C", width=22, command=clear)
clear_button.grid(row=5, column=0, columnspan=4, pady=5)

window.mainloop()
