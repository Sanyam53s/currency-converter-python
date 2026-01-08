import tkinter as tk
import threading
import requests

# Create GUI window
root = tk.Tk()
root.title("Currency Converter")
root.geometry("400x220")
root.configure(background="#e6e5e5")

# Variables
variable1 = tk.StringVar(root)
variable2 = tk.StringVar(root)
variable1.set("USD")
variable2.set("INR")

# Functions
def convert_currency():
    try:
        amount = float(Amount1_field.get())
        from_currency = variable1.get()
        to_currency = variable2.get()

        url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
        data = requests.get(url, timeout=5).json()
        rate = data["rates"][to_currency]

        result = round(amount * rate, 2)
        root.after(0, lambda: update_result(result))

    except:
        root.after(0, lambda: update_result("Error / No Net"))

def update_result(value):
    Amount2_field.delete(0, tk.END)
    Amount2_field.insert(0, value)

def clear_all():
    Amount1_field.delete(0, tk.END)
    Amount2_field.delete(0, tk.END)

# Labels
tk.Label(root, text="Currency Converter", bg="#663300", fg="white").grid(row=0, column=1)
tk.Label(root, text="Amount", bg="orange", fg="white").grid(row=1, column=0)
tk.Label(root, text="From Currency", bg="orange", fg="white").grid(row=2, column=0)
tk.Label(root, text="To Currency", bg="orange", fg="white").grid(row=3, column=0)
tk.Label(root, text="Converted Amount", bg="orange", fg="white").grid(row=5, column=0)

# Entry fields
Amount1_field = tk.Entry(root)
Amount2_field = tk.Entry(root)

Amount1_field.grid(row=1, column=1, ipadx=25)
Amount2_field.grid(row=5, column=1, ipadx=25)

# Dropdowns
currency_list = ["USD", "INR", "EUR", "CAD", "CNY", "DKK"]

tk.OptionMenu(root, variable1, *currency_list).grid(row=2, column=1)
tk.OptionMenu(root, variable2, *currency_list).grid(row=3, column=1)

# Buttons
tk.Button(
    root,
    text="Convert",
    bg="green",
    fg="white",
    command=lambda: threading.Thread(target=convert_currency).start()
).grid(row=4, column=1)

tk.Button(
    root,
    text="Clear",
    bg="red",
    fg="white",
    command=clear_all
).grid(row=6, column=1)

# Start GUI
root.mainloop()
