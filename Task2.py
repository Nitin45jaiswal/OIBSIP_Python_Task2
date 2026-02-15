# BMI Calculator - Black & Blue Theme

import os
import csv
import datetime
import tkinter as tk
from tkinter import messagebox

import pandas as pd
import matplotlib.pyplot as plt


FILE_NAME = "bmi_records.csv"


def ensure_storage_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "name", "weight_kg", "height_cm", "bmi", "status"])


def compute_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    return weight_kg / (height_m * height_m)


def classify_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


class BMIDashboard:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("BMI Calculator - Dark Edition")
        self.root.geometry("520x560")
        self.root.resizable(False, False)

        # Dark Theme Colors
        self.bg_color = "#0f0f0f"
        self.blue_color = "#1f6feb"
        self.text_color = "#ffffff"
        self.entry_bg = "#1c1c1c"

        self.root.configure(bg=self.bg_color)

        ensure_storage_file()
        self.last_bmi_value = None
        self.last_status = None

        self.build_layout()
        self.refresh_history()

    def build_layout(self):

        heading = tk.Label(
            self.root,
            text="BMI Calculator",
            font=("Segoe UI", 18, "bold"),
            bg=self.bg_color,
            fg=self.blue_color
        )
        heading.pack(pady=12)

        sub = tk.Label(
            self.root,
            text="Enter your details to calculate BMI and save your progress.",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.text_color
        )
        sub.pack()

        form = tk.Frame(self.root, bg=self.bg_color)
        form.pack(pady=15)

        label_style = {"bg": self.bg_color, "fg": self.text_color}

        tk.Label(form, text="Full Name:", font=("Segoe UI", 11), **label_style).grid(row=0, column=0, sticky="w", pady=6)
        self.name_box = tk.Entry(form, width=32, bg=self.entry_bg, fg=self.blue_color, insertbackground="white")
        self.name_box.grid(row=0, column=1, pady=6)

        tk.Label(form, text="Weight (kg):", font=("Segoe UI", 11), **label_style).grid(row=1, column=0, sticky="w", pady=6)
        self.weight_box = tk.Entry(form, width=32, bg=self.entry_bg, fg=self.blue_color, insertbackground="white")
        self.weight_box.grid(row=1, column=1, pady=6)

        tk.Label(form, text="Height (cm):", font=("Segoe UI", 11), **label_style).grid(row=2, column=0, sticky="w", pady=6)
        self.height_box = tk.Entry(form, width=32, bg=self.entry_bg, fg=self.blue_color, insertbackground="white")
        self.height_box.grid(row=2, column=1, pady=6)

        self.output_label = tk.Label(
            self.root,
            text="BMI: --   |   Category: --",
            font=("Segoe UI", 12, "bold"),
            bg=self.bg_color,
            fg=self.blue_color
        )
        self.output_label.pack(pady=10)

        buttons = tk.Frame(self.root, bg=self.bg_color)
        buttons.pack(pady=10)

        button_style = {
            "width": 15,
            "bg": self.blue_color,
            "fg": "white",
            "activebackground": "#1554c0",
            "activeforeground": "white",
            "bd": 0
        }

        tk.Button(buttons, text="Calculate BMI", command=self.calculate_action, **button_style).grid(row=0, column=0, padx=6)
        tk.Button(buttons, text="Save Record", command=self.save_action, **button_style).grid(row=0, column=1, padx=6)
        tk.Button(buttons, text="View Trend", command=self.plot_action, **button_style).grid(row=0, column=2, padx=6)

        tk.Label(
            self.root,
            text="Recent Records",
            font=("Segoe UI", 12, "bold"),
            bg=self.bg_color,
            fg=self.blue_color
        ).pack(pady=8)

        self.history_list = tk.Listbox(
            self.root,
            width=75,
            height=10,
            bg=self.entry_bg,
            fg=self.text_color,
            selectbackground=self.blue_color,
            highlightthickness=0
        )
        self.history_list.pack(padx=10, pady=5)

        footer = tk.Label(
            self.root,
            text="Note: BMI is a general indicator and not a medical diagnosis.",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg="#aaaaaa"
        )
        footer.pack(pady=8)

    def read_inputs(self):
        name = self.name_box.get().strip()
        weight_text = self.weight_box.get().strip()
        height_text = self.height_box.get().strip()

        if not name:
            raise ValueError("Name is required.")

        try:
            weight = float(weight_text)
            height = float(height_text)
        except ValueError:
            raise ValueError("Weight and height must be numeric values.")

        if weight < 10 or weight > 300:
            raise ValueError("Weight must be between 10 and 300 kg.")

        if height < 50 or height > 250:
            raise ValueError("Height must be between 50 and 250 cm.")

        return name, weight, height

    def calculate_action(self):
        try:
            _, weight, height = self.read_inputs()
            bmi_value = compute_bmi(weight, height)
            status = classify_bmi(bmi_value)

            self.last_bmi_value = bmi_value
            self.last_status = status

            self.output_label.config(text=f"BMI: {bmi_value:.2f}   |   Category: {status}")

        except ValueError as err:
            messagebox.showerror("Input Error", str(err))

    def save_action(self):
        try:
            name, weight, height = self.read_inputs()

            if self.last_bmi_value is None:
                messagebox.showerror("Not Ready", "Please calculate BMI before saving.")
                return

            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    timestamp,
                    name,
                    f"{weight:.2f}",
                    f"{height:.2f}",
                    f"{self.last_bmi_value:.2f}",
                    self.last_status
                ])

            messagebox.showinfo("Saved", "Your BMI record has been saved.")
            self.refresh_history()

        except ValueError as err:
            messagebox.showerror("Input Error", str(err))

    def refresh_history(self):
        self.history_list.delete(0, tk.END)

        df = pd.read_csv(FILE_NAME)
        if df.empty:
            self.history_list.insert(tk.END, "No records found yet.")
            return

        recent = df.tail(10)
        for _, row in recent.iterrows():
            line = f"{row['timestamp']} | {row['name']} | BMI: {row['bmi']} | {row['status']}"
            self.history_list.insert(tk.END, line)

    def plot_action(self):
        df = pd.read_csv(FILE_NAME)
        if df.empty:
            messagebox.showerror("No Data", "No records available to plot.")
            return

        name = self.name_box.get().strip()
        if name:
            df = df[df["name"].str.lower() == name.lower()]

        if df.empty:
            messagebox.showerror("No Data", "No records found for this name.")
            return

        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df = df.sort_values("timestamp")

        plt.figure(figsize=(7, 4))
        plt.plot(df["timestamp"], df["bmi"], marker="o")
        plt.title("BMI Progress Trend")
        plt.xlabel("Date")
        plt.ylabel("BMI")
        plt.xticks(rotation=25)
        plt.tight_layout()
        plt.show()


if __name__ == "__main__":
    root = tk.Tk()
    app = BMIDashboard(root)
    root.mainloop()
