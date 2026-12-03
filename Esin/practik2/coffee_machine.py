# Coffee vending machine - Practical assignment 2, variant 1.
import tkinter as tk
from tkinter import ttk

DENOMINATIONS = frozenset({1, 2, 5, 10, 50, 100, 200, 500})
PRODUCTS = {"Cappuccino": 35, "Espresso": 30, "Americano": 35, "Latte": 40}
RESET_DELAY_MS = 10_000


class CoffeeVendingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Coffee vending machine")
        self.root.geometry("620x560")
        self.root.minsize(520, 500)
        self.balance = 0
        self.busy = False
        self.reset_job = None
        self.denomination_var = tk.StringVar()
        self.product_var = tk.StringVar(value="")
        self.balance_var = tk.StringVar(value="Balance: 0 RUB")
        self.result_var = tk.StringVar(value="Enter one accepted coin or note.")
        self.goodbye_var = tk.StringVar(value="")
        self._build_ui()

    def _build_ui(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        self.root.rowconfigure(2, weight=1)
        payment = ttk.LabelFrame(self.root, text="1. INSERT COINS (RUB)", padding=12)
        payment.grid(row=0, column=0, padx=14, pady=(14, 8), sticky="ew")
        payment.columnconfigure(0, weight=1)
        self.entry = ttk.Entry(payment, textvariable=self.denomination_var)
        self.entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.insert_button = ttk.Button(payment, text="Insert", command=self.insert_money)
        self.insert_button.grid(row=0, column=1, sticky="ew")
        ttk.Label(payment, textvariable=self.balance_var).grid(
            row=1, column=0, columnspan=2, sticky="w", pady=(8, 0))

        products = ttk.LabelFrame(self.root, text="2. SELECT PRODUCT", padding=12)
        products.grid(row=1, column=0, padx=14, pady=8, sticky="nsew")
        products.columnconfigure(0, weight=1)
        for row, (name, price) in enumerate(PRODUCTS.items()):
            ttk.Radiobutton(products, text=f"{name}  -  {price} RUB",
                            value=name, variable=self.product_var).grid(
                row=row, column=0, sticky="w", pady=3)
        self.buy_button = ttk.Button(products, text="Buy selected drink",
                                     command=self.buy_selected)
        self.buy_button.grid(row=len(PRODUCTS), column=0, sticky="ew", pady=(10, 0))

        result = ttk.LabelFrame(self.root, text="3. GET YOUR PRODUCT", padding=12)
        result.grid(row=2, column=0, padx=14, pady=8, sticky="nsew")
        result.columnconfigure(0, weight=1)
        ttk.Label(result, textvariable=self.result_var, wraplength=550,
                  justify="left").grid(row=0, column=0, sticky="w")
        goodbye = ttk.LabelFrame(self.root, text="4. GOODBYE", padding=12)
        goodbye.grid(row=3, column=0, padx=14, pady=(8, 14), sticky="ew")
        ttk.Label(goodbye, textvariable=self.goodbye_var).grid(row=0, column=0, sticky="w")

    def _set_busy(self, value):
        self.busy = value
        state = "disabled" if value else "normal"
        self.insert_button.configure(state=state)
        self.buy_button.configure(state=state)
        self.entry.configure(state=state)

    def insert_money(self):
        if self.busy:
            return
        raw = self.denomination_var.get().strip()
        if not raw.isdecimal():
            self.result_var.set("Invalid input. Enter a whole RUB denomination.")
            return
        value = int(raw)
        if value not in DENOMINATIONS:
            allowed = ", ".join(str(x) for x in sorted(DENOMINATIONS))
            self.result_var.set(f"Invalid denomination. Accepted values: {allowed} RUB.")
            return
        self.balance += value
        self.denomination_var.set("")
        self.balance_var.set(f"Balance: {self.balance} RUB")
        self.result_var.set(f"Inserted {value} RUB. Current balance: {self.balance} RUB.")
        self.goodbye_var.set("")

    def buy_selected(self):
        if self.busy:
            return
        product = self.product_var.get()
        if product not in PRODUCTS:
            self.result_var.set("Select a drink before confirming the order.")
            return
        price = PRODUCTS[product]
        if self.balance < price:
            missing = price - self.balance
            self.result_var.set(
                f"Not enough money. Add {missing} RUB or choose another drink. "
                f"Current balance: {self.balance} RUB.")
            return
        paid = self.balance
        change = paid - price
        self.balance = 0
        self.balance_var.set("Balance: 0 RUB")
        self.result_var.set(
            f"Dispensing {product}. Inserted: {paid} RUB. "
            f"Price: {price} RUB. Change: {change} RUB.")
        self.goodbye_var.set("Have a nice day!")
        self._set_busy(True)
        self.reset_job = self.root.after(RESET_DELAY_MS, self.reset)

    def reset(self):
        self.balance = 0
        self.reset_job = None
        self.denomination_var.set("")
        self.product_var.set("")
        self.balance_var.set("Balance: 0 RUB")
        self.result_var.set("Enter one accepted coin or note.")
        self.goodbye_var.set("")
        self._set_busy(False)
        self.entry.focus_set()


def main():
    root = tk.Tk()
    CoffeeVendingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
