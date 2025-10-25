from tkinter import *
from datetime import datetime

root = Tk()
root.geometry("800x700")
root.title("Breakfast Billing System")

# Prices
prices = {
    'Idli': 30,
    'RiceBath': 40,
    'Dosa': 50,
    'Puri': 40,
    'Vada': 10,
    'CurdRice': 30,
    'TeaCoffee': 10
}

# Variables
Idli = StringVar()
RiceBath = StringVar()
Dosa = StringVar()
Puri = StringVar()
Vada = StringVar()
CurdRice = StringVar()
TeaCoffee = StringVar()
TotalPlates = StringVar()
TotalCost = StringVar()
OrderedItems = StringVar()

def calculate(event=None):
    try:
        qty_idli = int(Idli.get() or 0)
        qty_ricebath = int(RiceBath.get() or 0)
        qty_dosa = int(Dosa.get() or 0)
        qty_puri = int(Puri.get() or 0)
        qty_vada = int(Vada.get() or 0)
        qty_curd = int(CurdRice.get() or 0)
        qty_tea = int(TeaCoffee.get() or 0)
    except ValueError:
        TotalPlates.set("Invalid input")
        TotalCost.set("Invalid input")
        OrderedItems.set("Invalid input")
        token_box.delete(1.0, END)
        token_box.insert(END, "Invalid input")
        return

    # Prevent negative quantities
    if any(q < 0 for q in [qty_idli, qty_ricebath, qty_dosa, qty_puri, qty_vada, qty_curd, qty_tea]):
        token_box.config(state='normal')
        token_box.delete(1.0, END)
        token_box.insert(END, "❌ Invalid Input: Quantity cannot be negative.")
        token_box.config(state='disabled')
        return

    total_plates = qty_idli + qty_ricebath + qty_dosa + qty_puri + qty_vada + qty_curd + qty_tea
    total_price = (
        qty_idli * prices['Idli'] +
        qty_ricebath * prices['RiceBath'] +
        qty_dosa * prices['Dosa'] +
        qty_puri * prices['Puri'] +
        qty_vada * prices['Vada'] +
        qty_curd * prices['CurdRice'] +
        qty_tea * prices['TeaCoffee']
    )

    TotalPlates.set(str(total_plates))
    TotalCost.set(f"₹{total_price:.2f}")

    items = []
    if qty_idli: items.append(f"Idli x {qty_idli}")
    if qty_ricebath: items.append(f"RiceBath x {qty_ricebath}")
    if qty_dosa: items.append(f"Dosa x {qty_dosa}")
    if qty_puri: items.append(f"Puri x {qty_puri}")
    if qty_vada: items.append(f"Vada x {qty_vada}")
    if qty_curd: items.append(f"CurdRice x {qty_curd}")
    if qty_tea: items.append(f"TeaCoffee x {qty_tea}")

    order_summary = ', '.join(items) if items else "No items ordered"
    OrderedItems.set(order_summary)

    # Add date and time
    now = datetime.now()
    current_date = now.strftime("%d-%m-%Y")
    current_time = now.strftime("%I:%M:%S %p")

    # Update token (multi-line box)
    token_box.config(state='normal')
    token_box.delete(1.0, END)
    token_box.insert(END, f"🕒 Date: {current_date}   Time: {current_time}\n")
    token_box.insert(END, f"Items: {order_summary}\n")
    token_box.insert(END, f"Total Plates: {total_plates}\n")
    token_box.insert(END, f"Total Cost: ₹{total_price:.2f}")
    token_box.config(state='disabled')

def clear(event=None):
    Idli.set("")
    RiceBath.set("")
    Dosa.set("")
    Puri.set("")
    Vada.set("")
    CurdRice.set("")
    TeaCoffee.set("")
    TotalPlates.set("")
    TotalCost.set("")
    OrderedItems.set("")
    token_box.config(state='normal')
    token_box.delete(1.0, END)
    token_box.config(state='disabled')
    root.after(100, e1.focus_set)

def backspace_clear(event):
    clear()

def bind_arrows(entries):
    for i, entry in enumerate(entries):
        def go_up(e, idx=i):
            if idx > 0:
                entries[idx - 1].focus_set()
        def go_down(e, idx=i):
            if idx < len(entries) - 1:
                entries[idx + 1].focus_set()
        entry.bind("<Up>", go_up)
        entry.bind("<Down>", go_down)

# Heading
Label(root, text="Hotel Sanju's Kitchen", font=('arial', 20, 'bold'), fg='darkblue').grid(row=0, column=0, columnspan=2, pady=20)

# Inputs
Label(root, text="Idli (₹30)", font=('arial', 14)).grid(row=1, column=0, padx=10, pady=5, sticky=W)
e1 = Entry(root, textvariable=Idli, font=('arial', 14))
e1.grid(row=1, column=1)

Label(root, text="Rice Bath (₹40)", font=('arial', 14)).grid(row=2, column=0, padx=10, pady=5, sticky=W)
e2 = Entry(root, textvariable=RiceBath, font=('arial', 14))
e2.grid(row=2, column=1)

Label(root, text="Dosa (₹50)", font=('arial', 14)).grid(row=3, column=0, padx=10, pady=5, sticky=W)
e3 = Entry(root, textvariable=Dosa, font=('arial', 14))
e3.grid(row=3, column=1)

Label(root, text="Puri (₹40)", font=('arial', 14)).grid(row=4, column=0, padx=10, pady=5, sticky=W)
e4 = Entry(root, textvariable=Puri, font=('arial', 14))
e4.grid(row=4, column=1)

Label(root, text="Vada (₹10)", font=('arial', 14)).grid(row=5, column=0, padx=10, pady=5, sticky=W)
e5 = Entry(root, textvariable=Vada, font=('arial', 14))
e5.grid(row=5, column=1)

Label(root, text="Curd Rice (₹30)", font=('arial', 14)).grid(row=6, column=0, padx=10, pady=5, sticky=W)
e6 = Entry(root, textvariable=CurdRice, font=('arial', 14))
e6.grid(row=6, column=1)

Label(root, text="Tea/Coffee (₹10)", font=('arial', 14)).grid(row=7, column=0, padx=10, pady=5, sticky=W)
e7 = Entry(root, textvariable=TeaCoffee, font=('arial', 14))
e7.grid(row=7, column=1)

entry_list = [e1, e2, e3, e4, e5, e6, e7]
bind_arrows(entry_list)

# Output
Label(root, text="Ordered Items:", font=('arial', 14, 'bold')).grid(row=8, column=0, pady=10, padx=10, sticky=W)
Entry(root, textvariable=OrderedItems, font=('arial', 12), bg="lightgrey", state='readonly', readonlybackground='lightgrey').grid(row=8, column=1, padx=10)

Label(root, text="Total Plates:", font=('arial', 14, 'bold')).grid(row=9, column=0, pady=10, padx=10, sticky=W)
Entry(root, textvariable=TotalPlates, font=('arial', 14), bg="lightgrey", state='readonly', readonlybackground='lightgrey').grid(row=9, column=1, padx=10)

Label(root, text="Total Cost:", font=('arial', 14, 'bold'), fg="red").grid(row=10, column=0, pady=10, padx=10, sticky=W)
Entry(root, textvariable=TotalCost, font=('arial', 14), bg="lightgrey", state='readonly', readonlybackground='lightgrey').grid(row=10, column=1, padx=10)

# Token Display (multiline)
Label(root, text="Order Token:", font=('arial', 16, 'bold'), fg="green").grid(row=11, column=0, columnspan=2, pady=10)
token_box = Text(root, font=('arial', 12), height=5, width=50, bg="lightyellow", state='disabled')
token_box.grid(row=12, column=0, columnspan=2, padx=20)

# Buttons
Button(root, text="Calculate", font=('arial', 14), command=calculate, bg="lightgreen").grid(row=13, column=0, pady=20)
Button(root, text="Clear", font=('arial', 14), command=clear, bg="lightblue").grid(row=13, column=1)
Button(root, text="Exit", font=('arial', 14), bg="tomato", command=root.destroy).grid(row=14, column=0, columnspan=2, pady=10)

# Key bindings
root.bind('<Return>', calculate)
root.bind('<BackSpace>', backspace_clear)

# Start focus
e1.focus_set()

root.mainloop()
