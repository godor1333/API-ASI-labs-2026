import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Конвертер длины")
root.geometry("440x500")
root.resizable(False, False)
root.configure(bg="#ffe4ef")

rates = {
    "Дюймы": 0.0254,
    "Футы": 0.3048,
    "Ярды": 0.9144,
    "Мили": 1609.344,
}

unit = tk.StringVar(value="Дюймы")

header = tk.Frame(root, bg="#ff8fc7", height=90)
header.pack(fill="x")
header.pack_propagate(False)

header_inner = tk.Frame(header, bg="#ff8fc7")
header_inner.pack(expand=True)

tk.Label(
    header_inner,
    text="🎀",
    font=("Arial", 22),
    bg="#ff8fc7",
    fg="white"
).pack(side="left", padx=(0, 8))

tk.Label(
    header_inner,
    text="Конвертер длины",
    font=("Arial", 18, "bold"),
    bg="#ff8fc7",
    fg="white"
).pack(side="left")

tk.Label(
    header_inner,
    text="🎀",
    font=("Arial", 22),
    bg="#ff8fc7",
    fg="white"
).pack(side="left", padx=(8, 0))

body = tk.Frame(root, bg="#ffe4ef", padx=25, pady=20)
body.pack(fill="both", expand=True)

kitty = tk.Label(
    body,
    text="( ˶ˆ ᵕ ˆ˶ )  ♡",
    font=("Arial", 12),
    bg="#ffe4ef",
    fg="#d6488f"
)
kitty.pack(pady=(0, 10))

tk.Label(
    body,
    text="Длина в метрах ♡",
    font=("Arial", 11, "bold"),
    bg="#ffe4ef",
    fg="#d6488f"
).pack(anchor="w")

meters_frame = tk.Frame(body, bg="white", highlightbackground="#ff8fc7",
                        highlightthickness=2)
meters_frame.pack(fill="x", pady=(5, 15))

tk.Label(
    meters_frame,
    text="м",
    font=("Arial", 14, "bold"),
    bg="white",
    fg="#ff5fa2"
).pack(side="left", padx=(12, 0))

meters = tk.Entry(
    meters_frame,
    font=("Arial", 13),
    bd=0,
    bg="white",
    fg="#d6488f",
    insertbackground="#ff5fa2"
)
meters.pack(side="left", fill="x", expand=True, padx=10, ipady=10)

tk.Label(
    body,
    text="Единица измерения ♡",
    font=("Arial", 11, "bold"),
    bg="#ffe4ef",
    fg="#d6488f"
).pack(anchor="w")

unit_frame = tk.Frame(body, bg="#ffe4ef")
unit_frame.pack(fill="x", pady=(5, 15))

for code in rates:
    tk.Radiobutton(
        unit_frame,
        text=code,
        variable=unit,
        value=code,
        font=("Arial", 10, "bold"),
        bg="white",
        fg="#d6488f",
        activebackground="#ffd1e3",
        activeforeground="#d6488f",
        selectcolor="#ffd1e3",
        indicatoron=False,
        width=8,
        relief="flat",
        bd=0,
        highlightthickness=2,
        highlightbackground="#ff8fc7"
    ).pack(side="left", padx=(0, 6), ipady=8)

convert_btn = tk.Button(
    body,
    text="🎀 Конвертировать 🎀",
    command=lambda: convert(),
    font=("Arial", 12, "bold"),
    bg="#ff5fa2",
    fg="white",
    activebackground="#ff8fc7",
    activeforeground="white",
    relief="flat",
    bd=0,
    cursor="hand2"
)
convert_btn.pack(fill="x", ipady=10, pady=(10, 20))

result_card = tk.Frame(body, bg="white", highlightbackground="#ff8fc7",
                       highlightthickness=2)
result_card.pack(fill="x", ipady=15)

result_label = tk.Label(
    result_card,
    text="Введите длину и нажмите кнопку ♡",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#d6488f"
)
result_label.pack(expand=True)

footer = tk.Label(
    body,
    text="♡  made with love  ♡",
    font=("Arial", 9),
    bg="#ffe4ef",
    fg="#ff8fc7"
)
footer.pack(side="bottom", pady=(10, 0))


def convert():
    try:
        input_meters = float(meters.get().replace(",", "."))

        if input_meters <= 0:
            result_label.config(
                text="Недопустимое число (｡•́︿•̀｡)",
                fg="#e74c8c"
            )
            return

        selected_unit = unit.get()
        result = input_meters / rates[selected_unit]
        result_label.config(
            text=f"✨ {result:.2f} {selected_unit} ✨",
            fg="#d6488f"
        )

    except ValueError:
        result_label.config(
            text="Ошибка: введите число (╥﹏╥)",
            fg="#e74c8c"
        )


root.mainloop()