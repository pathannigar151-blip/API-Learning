import customtkinter as ctk

# Window setup
app = ctk.CTk()
app.title("Temperature Converter")
app.geometry("400x300")

# Function for conversion
def convert_temperature():
    try:
        celsius = float(temp_entry.get())
        fahrenheit = (celsius * 9/5) + 32
        result_label.configure(text=f"Result: {fahrenheit:.2f} °F")
    except ValueError:
        result_label.configure(text="Please enter a valid number")

# Header Label
header_label = ctk.CTkLabel(
    app,
    text="Temperature Converter",
    font=("Arial", 20, "bold")
)
header_label.grid(row=0, column=0, columnspan=2, pady=20)

# Input Label
input_label = ctk.CTkLabel(app, text="Enter Temperature (°C):")
input_label.grid(row=1, column=0, padx=20, pady=10, sticky="w")

# Entry Field
temp_entry = ctk.CTkEntry(app, placeholder_text="e.g., 25")
temp_entry.grid(row=1, column=1, padx=20, pady=10)

# Convert Button
convert_button = ctk.CTkButton(
    app,
    text="Convert to Fahrenheit",
    command=convert_temperature
)
convert_button.grid(row=2, column=0, columnspan=2, pady=15)

# Output Label
result_label = ctk.CTkLabel(app, text="Result:")
result_label.grid(row=3, column=0, columnspan=2, pady=10)

# Run application
app.mainloop()