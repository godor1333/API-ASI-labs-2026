import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ---------- Константы (устраняем «магические числа») ----------
MIN_AMOUNT = 100
MAX_DEPOSIT = 200_000
MAX_WITHDRAW = 50_000
MULTIPLICITY = 100
IDLE_TIMEOUT_MS = 60_000
CURRENCY = "₽"


class ATMApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("ATM — Банкомат")
        self.root.geometry("520x560")
        self.root.resizable(False, False)

        self.balance = 1000  # начальный баланс для демонстрации
        self.journal = []    # журнал операций (аудит)
        self.timer_id = None

        self._build_ui()
        self._reset_idle_timer()

    # ---------- UI ----------
    def _build_ui(self):
        # 1. Баланс
        frame_balance = tk.LabelFrame(self.root, text="1. БАЛАНС", padx=10, pady=6)
        #frame_balance.pack(fill="x", padx=10, pady=6)
        self.lbl_balance = tk.Label(
            frame_balance, text=self._balance_text(), font=("Arial", 16, "bold"), anchor="w"
        )
        self.lbl_balance.pack(fill="x")

        # 2. Ввод суммы
        frame_input = tk.LabelFrame(self.root, text="1. ВВЕДИТЕ СУММУ", padx=10, pady=6)
        frame_input.pack(fill="x", padx=10, pady=6)
        self.entry = tk.Entry(frame_input, font=("Arial", 14))
        self.entry.pack(fill="x", pady=(0, 6))
        self.entry.bind("<Return>", lambda e: self._on_enter())

        # 3. Операции
        frame_ops = tk.LabelFrame(self.root, text="2. ВЫБЕРИТЕ ОПЕРАЦИЮ", padx=10, pady=6)
        frame_ops.pack(fill="x", padx=10, pady=6)
        btn_row = tk.Frame(frame_ops)
        btn_row.pack(fill="x")
        self.btn_deposit = tk.Button(
            btn_row, text="Deposit (внести)", width=18, command=self.deposit
        )
        self.btn_deposit.pack(side="left", expand=True, padx=4)
        self.btn_withdraw = tk.Button(
            btn_row, text="Withdraw (снять)", width=18, command=self.withdraw
        )
        self.btn_withdraw.pack(side="left", expand=True, padx=4)
        self.btn_balance = tk.Button(
            btn_row, text="Balance (баланс)", width=18, command=self.show_balance
        )
        self.btn_balance.pack(side="left", expand=True, padx=4)

        # 4. Результат
        frame_result = tk.LabelFrame(self.root, text="3. РЕЗУЛЬТАТ", padx=10, pady=6)
        frame_result.pack(fill="both", expand=True, padx=10, pady=6)
        self.txt_result = tk.Text(
            frame_result, height=8, font=("Consolas", 11), state="disabled", wrap="word"
        )
        self.txt_result.pack(fill="both", expand=True)

        # 5. Завершение
        frame_end = tk.LabelFrame(self.root, text="4. ЗАВЕРШЕНИЕ", padx=10, pady=6)
        frame_end.pack(fill="x", padx=10, pady=6)
        tk.Button(frame_end, text="Завершить сеанс (Eject)", command=self.reset_session).pack(
            fill="x"
        )

    # ---------- Вспомогательное ----------
    def _balance_text(self) -> str:
        return f"Баланс: {self.balance:,} {CURRENCY}".replace(",", " ")

    def _update_balance_label(self):
        self.lbl_balance.config(text=self._balance_text())

    def _print(self, msg: str):
        self.txt_result.config(state="normal")
        self.txt_result.insert("end", msg + "\n")
        self.txt_result.see("end")
        self.txt_result.config(state="disabled")

    def _clear_result(self):
        self.txt_result.config(state="normal")
        self.txt_result.delete("1.0", "end")
        self.txt_result.config(state="disabled")

    def _log(self, op: str, amount: int, ok: bool, note: str = ""):
        self.journal.append(
            {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "op": op,
                "amount": amount,
                "ok": ok,
                "note": note,
            }
        )

    def _reset_idle_timer(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        self.timer_id = self.root.after(IDLE_TIMEOUT_MS, self._on_idle_timeout)

    def _on_idle_timeout(self):
        self._print("⏱ Таймаут бездействия — сеанс сброшен.")
        self.reset_session()

    # ---------- Парсинг суммы ----------
    def _parse_amount(self):
        raw = self.entry.get().strip()
        if not raw:
            return None, "Некорректный ввод: пустое поле"
        if not raw.isdigit():
            return None, "Некорректный ввод: введите целое число"
        amount = int(raw)
        if amount <= 0:
            return None, "Некорректная сумма: должна быть > 0"
        if amount % MULTIPLICITY != 0:
            return None, f"Сумма должна быть кратна {MULTIPLICITY} {CURRENCY}"
        return amount, None

    def _on_enter(self):
        # Enter работает как кнопка Deposit по умолчанию
        self.deposit()

    # ---------- Операции ----------
    def show_balance(self):
        self._reset_idle_timer()
        self._clear_result()
        self._print(f"Текущий баланс: {self.balance:,} {CURRENCY}".replace(",", " "))

    def deposit(self):
        self._reset_idle_timer()
        self._clear_result()
        amount, err = self._parse_amount()
        if err:
            self._print(f"✖ {err}")
            self._log("DEPOSIT", -1, False, err)
            return
        if amount > MAX_DEPOSIT:
            msg = f"✖ Превышен лимит внесения ({MAX_DEPOSIT:,} {CURRENCY})".replace(",", " ")
            self._print(msg)
            self._log("DEPOSIT", amount, False, "limit")
            return

        self.balance += amount
        self._update_balance_label()
        self._print(f"✔ Внесено: {amount:,} {CURRENCY}".replace(",", " "))
        self._print(f"Новый баланс: {self.balance:,} {CURRENCY}".replace(",", " "))
        self._log("DEPOSIT", amount, True)

    def withdraw(self):
        self._reset_idle_timer()
        self._clear_result()
        amount, err = self._parse_amount()
        if err:
            self._print(f"✖ {err}")
            self._log("WITHDRAW", -1, False, err)
            return
        if amount > MAX_WITHDRAW:
            msg = f"✖ Превышен лимит снятия ({MAX_WITHDRAW:,} {CURRENCY})".replace(",", " ")
            self._print(msg)
            self._log("WITHDRAW", amount, False, "limit")
            return
        if amount > self.balance:
            msg = f"✖ Недостаточно средств. Доступно: {self.balance:,} {CURRENCY}".replace(
                ",", " "
            )
            self._print(msg)
            self._log("WITHDRAW", amount, False, "no funds")
            return

        # Выдача купюрами (упрощённо: 5000, 2000, 1000, 500, 100)
        notes = {}
        rest = amount
        for nominal in (5000, 2000, 1000, 500, 100):
            count, rest = divmod(rest, nominal)
            if count:
                notes[nominal] = count
        if rest != 0:
            self._print(f"✖ Невозможно выдать сумму {amount} {CURRENCY} купюрами")
            self._log("WITHDRAW", amount, False, "denomination")
            return

        self.balance -= amount
        self._update_balance_label()
        self._print(f"✔ Выдано: {amount:,} {CURRENCY}".replace(",", " "))
        self._print("Купюры: " + ", ".join(f"{n}×{k}" for n, k in notes.items()))
        self._print(f"Новый баланс: {self.balance:,} {CURRENCY}".replace(",", " "))
        self._log("WITHDRAW", amount, True, str(notes))

    def reset_session(self):
        self._reset_idle_timer()
        self.entry.delete(0, "end")
        self._clear_result()
        self._print("Сеанс завершён. Карта возвращена. Хорошего дня!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ATMApp(root)
    root.mainloop()