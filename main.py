import customtkinter as ctk
import requests

def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_curr = from_menu.get()
        to_curr = to_menu.get()
        
        # Exchange rate
        url = f"https://api.exchangerate-api.com/v4/latest/{from_curr}"
        response = requests.get(url)
        data = response.json()
        
        rate = data['rates'][to_curr]
        result = amount * rate
        
        result_label.configure(text=f"{result:,.2f} {to_curr}")
        
    except ValueError:
        result_label.configure(text="Enter valid number!")
    except:
        result_label.configure(text="Error!")

# UI
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")
app = ctk.CTk()
app.iconbitmap("logo.ico")
app.title("PyCurrency Compass")
app.geometry("400x400")

# Title
title = ctk.CTkLabel(app, text="Currency Converter", font=("Arial", 24, "bold"))
title.pack(pady=20)

# input
amount_entry = ctk.CTkEntry(app, placeholder_text="Enter amount", width=250, height=40, font=("Arial", 16))
amount_entry.pack(pady=10)

dropdown_frame = ctk.CTkFrame(app, fg_color="transparent")
dropdown_frame.pack(pady=20)

currencies = ["USD", "EUR", "GBP", "JPY", "INR", "CAD", "AUD", "CNY"]

from_menu = ctk.CTkComboBox(dropdown_frame, values=currencies, width=120)
from_menu.set("USD")
from_menu.grid(row=0, column=0, padx=10)

arrow = ctk.CTkLabel(dropdown_frame, text="→", font=("Arial", 20))
arrow.grid(row=0, column=1)

to_menu = ctk.CTkComboBox(dropdown_frame, values=currencies, width=120)
to_menu.set("EUR")
to_menu.grid(row=0, column=2, padx=10)

# button
convert_btn = ctk.CTkButton(app, text="Convert", command=convert_currency, width=200, height=40, font=("Arial", 16))
convert_btn.pack(pady=20)

# Result
result_label = ctk.CTkLabel(app, text="---", font=("Arial", 28, "bold"))
result_label.pack(pady=20)

app.mainloop()