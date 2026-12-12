"""Coffee vending machine with a small Tkinter interface."""

import tkinter as tk
from tkinter import ttk


# Prices and accepted cash denominations are explicit so they can be updated
# in one place. Prices are example values for this practical assignment.
MENU = {
    "Espresso": 30,
    "Americano": 40,
    "Cappuccino": 50,
    "Latte": 55,
}
DENOMINATIONS = {1, 2, 5, 10, 50, 100, 200, 500}
RESET_DELAY_MS = 10_000


class CoffeeMachine:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Coffee Machine")
        self.root.geometry("620x535")
        self.root.minsize(580, 500)
        self.root.configure(padx=22, pady=18)

        self.balance = 0
        self.reset_job = None
        self.drink_buttons: list[ttk.Button] = []

        self._build_interface()
        self._update_balance()
        self.root.protocol("WM_DELETE_WINDOW", self._close)

    def _build_interface(self) -> None:
        style = ttk.Style(self.root)
        style.configure("Title.TLabel", font=("Arial", 19, "bold"))
        style.configure("Section.TLabel", font=("Arial", 11, "bold"))
        style.configure("Drink.TButton", padding=(8, 10), font=("Arial", 10))
        style.configure("Result.TLabel", font=("Arial", 10))

        ttk.Label(self.root, text="COFFEE MACHINE", style="Title.TLabel").pack(
            anchor="w", pady=(0, 4)
        )
        ttk.Label(
            self.root,
            text="Insert cash, then choose a drink.",
        ).pack(anchor="w", pady=(0, 16))

        cash_frame = ttk.LabelFrame(self.root, text="Insert coins", padding=12)
        cash_frame.pack(fill="x", pady=(0, 14))
        ttk.Label(cash_frame, text="Coin or note value (RUB):").grid(
            row=0, column=0, sticky="w", padx=(0, 10)
        )
        self.cash_entry = ttk.Entry(cash_frame, width=14)
        self.cash_entry.grid(row=0, column=1, sticky="w", padx=(0, 10))
        self.insert_button = ttk.Button(
            cash_frame, text="Insert", command=self.insert_cash
        )
        self.insert_button.grid(row=0, column=2, sticky="w")
        self.cash_entry.bind("<Return>", lambda _event: self.insert_cash())
        ttk.Label(
            cash_frame,
            text="Accepted values: 1, 2, 5, 10, 50, 100, 200, 500 RUB",
        ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(9, 0))

        self.balance_value = ttk.Label(
            self.root, text="Current balance: 0 RUB", style="Section.TLabel"
        )
        self.balance_value.pack(anchor="w", pady=(0, 14))

        menu_frame = ttk.LabelFrame(self.root, text="Choose a drink", padding=10)
        menu_frame.pack(fill="x", pady=(0, 14))
        for column, (drink, price) in enumerate(MENU.items()):
            button = ttk.Button(
                menu_frame,
                text=f"{drink}\n{price} RUB",
                style="Drink.TButton",
                command=lambda name=drink: self.select_drink(name),
            )
            button.grid(row=0, column=column, sticky="ew", padx=4, pady=4)
            menu_frame.columnconfigure(column, weight=1)
            self.drink_buttons.append(button)

        ttk.Label(self.root, text="Get your product", style="Section.TLabel").pack(
            anchor="w", pady=(0, 4)
        )
        self.product_message = ttk.Label(
            self.root,
            text="Your order details will appear here.",
            style="Result.TLabel",
            justify="left",
            wraplength=550,
        )
        self.product_message.pack(fill="x", anchor="w", pady=(0, 10))

        ttk.Label(self.root, text="Goodbye", style="Section.TLabel").pack(
            anchor="w", pady=(0, 4)
        )
        self.goodbye_message = ttk.Label(
            self.root,
            text="Welcome. Have a nice day!",
            style="Result.TLabel",
            justify="left",
            wraplength=550,
        )
        self.goodbye_message.pack(fill="x", anchor="w", pady=(0, 8))

        self.status_message = ttk.Label(
            self.root, text="", foreground="#8A3B12", wraplength=550
        )
        self.status_message.pack(fill="x", anchor="w")
        self.cash_entry.focus_set()

    def _update_balance(self) -> None:
        self.balance_value.config(text=f"Current balance: {self.balance} RUB")

    def insert_cash(self) -> None:
        raw_value = self.cash_entry.get().strip()
        if not raw_value.isascii() or not raw_value.isdigit():
            self.status_message.config(
                text="Enter one accepted coin or note value as a whole number."
            )
            return
        denomination = int(raw_value)

        if denomination not in DENOMINATIONS:
            self.status_message.config(
                text="This value is not an accepted Russian coin or note."
            )
            return

        self.balance += denomination
        self.cash_entry.delete(0, tk.END)
        self._update_balance()
        self.status_message.config(text=f"Accepted {denomination} RUB.")

    def select_drink(self, drink: str) -> None:
        price = MENU.get(drink)
        if price is None:
            self.status_message.config(text="Choose a drink from the menu.")
            return

        if self.balance < price:
            missing = price - self.balance
            self.product_message.config(
                text=(
                    f"Not enough coins. Current balance: {self.balance} RUB. "
                    f"Price: {price} RUB. Missing: {missing} RUB. Insert more coins."
                )
            )
            self.goodbye_message.config(text="")
            self.status_message.config(text="Your balance has been kept.")
            return

        change = self.balance - price
        self.product_message.config(
            text=f"Inserted: {self.balance} RUB\nChange: {change} RUB"
        )
        self.goodbye_message.config(text=f"{drink} is ready. Have a nice day!")
        self.status_message.config(text="The machine will reset in 10 seconds.")
        self._set_controls_enabled(False)
        self.reset_job = self.root.after(RESET_DELAY_MS, self._reset)

    def _set_controls_enabled(self, enabled: bool) -> None:
        state = "normal" if enabled else "disabled"
        self.cash_entry.configure(state=state)
        self.insert_button.configure(state=state)
        for button in self.drink_buttons:
            button.configure(state=state)

    def _reset(self) -> None:
        self.reset_job = None
        self.balance = 0
        self.cash_entry.configure(state="normal")
        self.cash_entry.delete(0, tk.END)
        self._set_controls_enabled(True)
        self._update_balance()
        self.product_message.config(text="Your order details will appear here.")
        self.goodbye_message.config(text="Welcome. Have a nice day!")
        self.status_message.config(text="")
        self.cash_entry.focus_set()

    def _close(self) -> None:
        if self.reset_job is not None:
            self.root.after_cancel(self.reset_job)
            self.reset_job = None
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    CoffeeMachine(root)
    root.mainloop()


if __name__ == "__main__":
    main()
