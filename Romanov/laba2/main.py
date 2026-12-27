import tkinter as tk

# перевод выбранной единицы в Мбит/с
UNITS = {"Кбит/с": 0.001, "Мбит/с": 1, "Гбит/с": 1000}


def transfer_time(size_text, speed_text, unit):
    """Возвращает строку с результатом расчета времени передачи файла."""
    try:
        size = float(size_text.replace(",", "."))
        speed = float(speed_text.replace(",", "."))
    except ValueError:
        return "Ошибка: введите числа"
    if size <= 0 or speed <= 0:
        return "Значения должны быть больше нуля"
    seconds = size * 8 / (speed * UNITS[unit])
    return f"Время передачи: {seconds:.2f} с"


def main():
    root = tk.Tk()
    root.title("Калькулятор времени передачи файла")
    root.geometry("420x260")
    root.resizable(False, False)

    tk.Label(root, text="Размер файла, МБ:").grid(row=0, column=0, padx=15, pady=12, sticky="w")
    size = tk.Entry(root)
    size.grid(row=0, column=1, columnspan=2)

    tk.Label(root, text="Скорость канала:").grid(row=1, column=0, padx=15, pady=12, sticky="w")
    speed = tk.Entry(root)
    speed.grid(row=1, column=1, columnspan=2)

    unit = tk.StringVar()
    for i, name in enumerate(UNITS):
        tk.Radiobutton(root, text=name, variable=unit, value=name,
                       tristatevalue="-").grid(row=2, column=i, pady=8)

    result = tk.Label(root, text="", font=("Arial", 11))
    result.grid(row=4, column=0, columnspan=3, pady=10)

    tk.Button(root, text="Рассчитать", command=lambda: result.config(
        text=transfer_time(size.get(), speed.get(), unit.get()))
    ).grid(row=3, column=0, columnspan=3, pady=8)

    root.mainloop()


if __name__ == "__main__":
    main()
