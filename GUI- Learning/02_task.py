import customtkinter as ctk

# ---------- SETTINGS ----------
ctk.set_appearance_mode("System")   # Light / Dark / System
ctk.set_default_color_theme("blue")

# ---------- FUNCTIONS ----------

def say_hello():
    name = name_entry.get()
    hello_label.configure(text=f"Hello {name}")

def add_numbers():
    try:
        n1 = int(num1_entry.get())
        n2 = int(num2_entry.get())
        sum_label.configure(text=f"Sum = {n1 + n2}")
    except:
        sum_label.configure(text="Enter valid numbers")

def login_check():
    username = user_entry.get()
    password = pass_entry.get()

    if username == "admin" and password == "1234":
        login_label.configure(text="Login Success", text_color="green")
    else:
        login_label.configure(text="Login Failed", text_color="red")


# ---------- WINDOW ----------
app = ctk.CTk()
app.title("Login page")
app.geometry("250x250")

# ---------- NAME INPUT ----------
ctk.CTkLabel(app, text="Name Input App", font=("Arial", 16, "bold")).pack(pady=5)

name_entry = ctk.CTkEntry(app, placeholder_text="Enter your name")
name_entry.pack(pady=5)

ctk.CTkButton(app, text="Say Hello", command=say_hello).pack(pady=5)

hello_label = ctk.CTkLabel(app, text="")
hello_label.pack(pady=10)


# ---------- NUMBER ADDER ----------
ctk.CTkLabel(app, text="Two Number Adder", font=("Arial", 16, "bold")).pack(pady=5)

num1_entry = ctk.CTkEntry(app, placeholder_text="Enter first number")
num1_entry.pack(pady=5)

num2_entry = ctk.CTkEntry(app, placeholder_text="Enter second number")
num2_entry.pack(pady=5)

ctk.CTkButton(app, text="Add Numbers", command=add_numbers).pack(pady=5)

sum_label = ctk.CTkLabel(app, text="")
sum_label.pack(pady=10)


# ---------- LOGIN VALIDATION ----------
ctk.CTkLabel(app, text="Login Validation", font=("Arial", 16, "bold")).pack(pady=5)

user_entry = ctk.CTkEntry(app, placeholder_text="Username")
user_entry.pack(pady=5)

pass_entry = ctk.CTkEntry(app, placeholder_text="Password", show="*")
pass_entry.pack(pady=5)

ctk.CTkButton(app, text="Login", command=login_check).pack(pady=5)

login_label = ctk.CTkLabel(app, text="")
login_label.pack(pady=10)


app.mainloop()