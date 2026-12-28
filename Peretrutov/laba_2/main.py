import tkinter as tk

root = tk.Tk()
root.title("Перетрутов М.Н., АСИ 23-1")
root.geometry("420x330")
root.resizable(False, False)

discounts = {"Обычная": 3, "Серебряная": 5, "Золотая": 10}
card = tk.StringVar()

tk.Label(root, text="Калькулятор скидки", font=("Arial", 16, "bold")).place(x=95, y=15)
tk.Label(root, text="Сумма покупки, руб.:").place(x=30, y=70)
amount = tk.Entry(root)
amount.place(x=200, y=70, width=170)
tk.Label(root, text="Карта клиента:").place(x=30, y=115)
for x, name in ((30, "Обычная"), (150, "Серебряная"), (290, "Золотая")):
    tk.Radiobutton(root, text=name, variable=card, value=name).place(x=x, y=145)
result = tk.Label(root, text="", font=("Arial", 11))
result.place(x=30, y=205)


def calculate():
    try:
        value = float(amount.get().replace(",", "."))
    except ValueError:
        result.config(text="Ошибка: введите число")
        return
    if value <= 0:
        result.config(text="Сумма должна быть положительной")
        return
    total = value * (100 - discounts[card.get()]) / 100
    result.config(text=f"К оплате: {total:.2f} руб.")


tk.Button(root, text="Рассчитать", command=calculate).place(x=165, y=260)
root.mainloop()
