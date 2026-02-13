import customtkinter as ctk

# Create window
app = ctk.CTk()
app.title("CustomTkinter Example")
app.geometry("300x200")

# Create Label
label = ctk.CTkLabel(app, text="Hello, Welcome!")
label.pack(pady=20)

# Create Button
button = ctk.CTkButton(app, text="Click Me")
button.pack(pady=10)

# Run the window
app.mainloop()