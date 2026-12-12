import tkinter as tk

root = tk.Tk()
root.title("Бычков, АСИ 23-1")
root.geometry("400x440")
root.resizable(False, False)

# цены на товары
products = {
    "Пицца": 1000,
    "Бургер": 350,
    "Шаурма": 250,
    "Суши": 900
}

tk.Label(
    root,
    text="Магазин",
    font=("Arial", 16, "bold")
).place(x=150, y=15)

tk.Label(
    root,
    text="Введите баланс (руб.):"
).place(x=30, y=65)

balance = tk.Entry(root)
balance.place(x=200, y=65, width=150)

tk.Label(
    root,
    text="Выберите товары:"
).place(x=30, y=110)

# словарь для хранения переменных чекбоксов
selected = {}

tk.Checkbutton(
    root,
    text="Пицца (1000)",
    variable=selected.setdefault("Пицца", tk.BooleanVar())
).place(x=30, y=140)

tk.Checkbutton(
    root,
    text="Бургер (350)",
    variable=selected.setdefault("Бургер", tk.BooleanVar())
).place(x=150, y=140)

tk.Checkbutton(
    root,
    text="Шаурма (250)",
    variable=selected.setdefault("Шаурма", tk.BooleanVar())
).place(x=30, y=170)

tk.Checkbutton(
    root,
    text="Суши (900)",
    variable=selected.setdefault("Суши", tk.BooleanVar())
).place(x=150, y=170)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    wraplength=340,
    justify="left"
)
result_label.place(x=30, y=215)


def buy():
    try:
        input_balance = float(balance.get().replace(",", "."))

        if input_balance < 0:
            result_label.config(text="Недопустимое число")
            return

        # собираем выбранные товары
        chosen = [name for name, var in selected.items() if var.get()]

        if not chosen:
            result_label.config(text="Товар не выбран")
            return

        total = sum(products[name] for name in chosen)

        if input_balance < total:
            result_label.config(text="Недостаточно средств")
            return

        # формируем список покупок
        lines = "\n".join(f"  • {name} — {products[name]} руб." for name in chosen)

        result_label.config(
            text=f"Вы купили:\n{lines}\n"
                 f"Итоговая сумма: {total} руб.\n"
                 f"Сдача: {input_balance - total:.2f} руб.\n"
                 f"Приятного аппетита!"
        )

    except ValueError:
        result_label.config(
            text="Нечисловое значение"
        )


tk.Button(
    root,
    text="Купить",
    command=buy
).place(x=160, y=380)

root.mainloop()