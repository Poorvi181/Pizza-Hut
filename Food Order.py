import tkinter as tk
from tkinter import ttk

win = tk.Tk()
win.title("Pizza App")
win.configure(bg='red')

tk.Label(win, text="Welcome to Pizza Hut", bg='red').pack(pady=5)

tk.Label(win, text="Select Your Fav Pizza:", bg='red').pack()
pizza_var = tk.StringVar()
ttk.Combobox(win, textvariable=pizza_var, values=["Veg Extravaganza", "Pepperoni", "Farmhouse"]).pack()

tk.Label(win, text="Enter Quantity:", bg='red').pack()
qty_var = tk.StringVar()
ttk.Combobox(win, textvariable=qty_var, values=[str(i) for i in range(1, 11)]).pack()

tk.Label(win, text="Size:", bg='red').pack()
size_var = tk.StringVar()
tk.Radiobutton(win, text="S", variable=size_var, value="S", bg='red').pack()
tk.Radiobutton(win, text="M", variable=size_var, value="M", bg='red').pack()
tk.Radiobutton(win, text="L", variable=size_var, value="L", bg='red').pack()

result_label = tk.Label(win, text="", bg='red')
result_label.pack(pady=10)

def m():
    pizza = pizza_var.get()
    qty = qty_var.get()
    size = size_var.get()
    size_text = {"S": "Small", "M": "Medium", "L": "Large"}.get(size, "")
    result_label.config(text="You ordered " + qty + " " + pizza + " " + size_text + " Size Pizza(s)")

tk.Button(win, text="Order", command=m).pack(pady=10)

win.mainloop()
