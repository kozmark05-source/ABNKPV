import tkinter as tk
from tkinter import ttk, messagebox
import random

from KM_utils import (
    km_calculate_calories,
    km_current_time_text,
    km_default_exercises,
    km_append_workout_line,
)


class KMWorkoutApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Edzésnapló")
        self.root.geometry("750x450")
        self.root.minsize(650, 400)

        self.exercise_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.intensity_var = tk.StringVar(value="közepes")
        self.unit_var = tk.StringVar(value="perc")
        self.total_calories_var = tk.StringVar(value="Összes kalória: 0")
        self.suggestion_var = tk.StringVar(
            value="Véletlen edzésötlet itt fog megjelenni."
        )

        self.total_calories = 0
        self.exercises = km_default_exercises()

        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill="both", expand=True)

        form_frame = ttk.Frame(main_frame)
        form_frame.pack(fill="x")

        ttk.Label(form_frame, text="Gyakorlat:").grid(row=0, column=0, sticky="w")
        self.exercise_entry = ttk.Entry(
            form_frame, textvariable=self.exercise_var, width=25
        )
        self.exercise_entry.grid(row=0, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form_frame, text="Mennyiség:").grid(row=1, column=0, sticky="w")
        self.amount_entry = ttk.Entry(
            form_frame, textvariable=self.amount_var, width=10
        )
        self.amount_entry.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        ttk.Label(form_frame, text="Egység:").grid(row=1, column=2, sticky="w")
        self.unit_combo = ttk.Combobox(
            form_frame,
            textvariable=self.unit_var,
            values=["perc", "ismétlés"],
            state="readonly",
            width=10,
        )
        self.unit_combo.grid(row=1, column=3, padx=5, pady=2, sticky="w")

        ttk.Label(form_frame, text="Intenzitás:").grid(row=2, column=0, sticky="w")
        self.intensity_combo = ttk.Combobox(
            form_frame,
            textvariable=self.intensity_var,
            values=["alacsony", "közepes", "magas"],
            state="readonly",
            width=12,
        )
        self.intensity_combo.grid(row=2, column=1, padx=5, pady=2, sticky="w")

        add_button = ttk.Button(
            form_frame, text="Hozzáadás", command=self.km_add_workout
        )
        add_button.grid(row=0, column=4, rowspan=3, padx=10, pady=2, sticky="nswe")

        form_frame.columnconfigure(1, weight=1)

        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill="both", expand=True, pady=(10, 0))

        self.workout_listbox = tk.Listbox(list_frame, height=10)
        self.workout_listbox.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            list_frame, orient="vertical", command=self.workout_listbox.yview
        )
        scrollbar.pack(side="right", fill="y")
        self.workout_listbox.config(yscrollcommand=scrollbar.set)

        bottom_frame = ttk.Frame(main_frame)
        bottom_frame.pack(fill="x", pady=(10, 0))

        total_label = ttk.Label(bottom_frame, textvariable=self.total_calories_var)
        total_label.pack(anchor="w")

        suggestion_button = ttk.Button(
            bottom_frame,
            text="Véletlen edzésötlet",
            command=self.km_random_workout,
        )
        suggestion_button.pack(anchor="w", pady=(5, 0))

        suggestion_label = ttk.Label(
            bottom_frame, textvariable=self.suggestion_var, wraplength=700
        )
        suggestion_label.pack(anchor="w", pady=(2, 0))

        self.root.bind("<Return>", self.km_add_workout_event)

    def km_add_workout(self):
        exercise = self.exercise_var.get().strip()
        amount_text = self.amount_var.get().strip()
        intensity = self.intensity_var.get()
        unit = self.unit_var.get()

        if not exercise:
            messagebox.showwarning("Hiányzó adat", "Add meg a gyakorlat nevét.")
            return

        try:
            amount = int(amount_text)
            if amount <= 0:
                raise ValueError
        except Exception:
            messagebox.showerror(
                "Hiba", "A mennyiség mezőbe pozitív egész számot írj."
            )
            return

        calories = km_calculate_calories(amount, intensity, unit)
        self.total_calories += calories
        self.total_calories_var.set(f"Összes kalória: {self.total_calories}")

        time_text = km_current_time_text()
        line = (
            f"{time_text} | {exercise} | {amount} {unit} | "
            f"{intensity} | {calories} kcal"
        )
        self.workout_listbox.insert(tk.END, line)

        km_append_workout_line("edzesnaplo.txt", line)

        self.exercise_var.set("")
        self.amount_var.set("")

    def km_add_workout_event(self, event):
        self.km_add_workout()

    def km_random_workout(self):
        suggestions = list(self.exercises)
        random.shuffle(suggestions)
        exercise = random.choice(suggestions)
        unit = random.choice(["perc", "ismétlés"])
        amount = random.randint(10, 40)
        intensity = random.choice(["alacsony", "közepes", "magas"])
        text = f"Próbáld ki: {exercise}, {amount} {unit}, intenzitás: {intensity}."
        self.suggestion_var.set(text)
