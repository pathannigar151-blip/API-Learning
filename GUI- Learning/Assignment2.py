import customtkinter as ctk

# Create window
app = ctk.CTk()
app.title("Simple Form")
app.geometry("300x200")

# Name Label
name_label = ctk.CTkLabel(app, text="Enter Name:")
name_label.pack(pady=10)

# Name Entry
name_entry = ctk.CTkEntry(app)
name_entry.pack(pady=5)

# Function for button
def submit():
    name = name_entry.get()
    print("Name:", name)

# Submit Button
submit_button = ctk.CTkButton(app, text="Submit", command=submit)
submit_button.pack(pady=10)

# Run application
app.mainloop()