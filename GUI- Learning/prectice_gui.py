from customtkinter import *

app = CTk()
app.geometry("400x400")

set_appearance_mode("dark")

btn = CTkButton(master=app, text="Click Me", corner_radius=32, fg_color="transparent", hover_color="#C850C0", border_color="#FFCC70", border_width=2)

btn.place(relx=0.5, rely=0.5, anchor=CENTER)

app.mainloop()
 

 