import tkinter as tk
from tkinter import ttk, messagebox

def convert_length():
    try:
        input_value = float(entry_value.get())
        from_unit = combo_from.get()
        to_unit = combo_to.get()
        
        # Base conversion: convert everything to meters first
        conversions_to_meters = {
            "Meters": 1.0,
            "Kilometers": 1000.0,
            "Centimeters": 0.01,
            "Millimeters": 0.001,
            "Miles": 1609.34,
            "Yards": 0.9144,
            "Feet": 0.3048,
            "Inches": 0.0254
        }
        
        # Convert input to meters
        value_in_meters = input_value * conversions_to_meters[from_unit]
        
        # Convert from meters to target unit
        result_value = value_in_meters / conversions_to_meters[to_unit]
        
        # Display the result
        label_result.config(text=f"{input_value} {from_unit} = {result_value:.4f} {to_unit}")
        
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# --- GUI Setup ---
root = tk.Tk()
root.title("Length Converter")
root.geometry("400x300")
root.config(padx=20, pady=20)

# Title Label
title_label = tk.Label(root, text="Length Converter", font=("Arial", 16, "bold"))
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

# Value to convert
label_val = tk.Label(root, text="Enter value:")
label_val.grid(row=1, column=0, sticky="w")
entry_value = tk.Entry(root, width=15)
entry_value.grid(row=1, column=1, pady=5)

# From Unit
label_from = tk.Label(root, text="Convert from:")
label_from.grid(row=2, column=0, sticky="w")
units = ["Millimeters", "Centimeters", "Meters", "Kilometers", "Inches", "Feet", "Yards", "Miles"]
combo_from = ttk.Combobox(root, values=units, state="readonly", width=12)
combo_from.current(2) # Default to Meters
combo_from.grid(row=2, column=1, pady=5)

# To Unit
label_to = tk.Label(root, text="Convert to:")
label_to.grid(row=3, column=0, sticky="w")
combo_to = ttk.Combobox(root, values=units, state="readonly", width=12)
combo_to.current(3) # Default to Kilometers
combo_to.grid(row=3, column=1, pady=5)

# Convert Button
button_convert = tk.Button(root, text="Convert", command=convert_length, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
button_convert.grid(row=4, column=0, columnspan=2, pady=20)

# Result Label
label_result = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="blue")
label_result.grid(row=5, column=0, columnspan=2)

root.mainloop()
