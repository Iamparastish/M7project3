import tkinter as tk
from tkinter import messagebox

def convert_to_cm():
    try:
        inches = float(entry_inches.get())
        cm = inches * 2.54
        result_label.config(text=f"Length in cm: {cm:.2f}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Inches to Centimeters Converter")
root.geometry("300x200")

# Input field
tk.Label(root, text="Enter length in inches:").pack(pady=5)
entry_inches = tk.Entry(root)
entry_inches.pack(pady=5)

# Convert button
tk.Button(root, text="Convert", command=convert_to_cm).pack(pady=10)

# Result label
result_label = tk.Label(root, text="")
result_label.pack(pady=5)

# Run the application
root.mainloop()