import tkinter as tk
from tkinter import ttk, messagebox
import requests

API_KEY = "7f6168398a5fc2203353c4843592bd96"

# Function to fetch weather
def fetch_weather():
    city = city_var.get()

    if city == "":
        messagebox.showerror("Error", "Please enter/select a city")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    if data.get("cod") != 200:
        messagebox.showerror("Error", "City not found!")
        return

    main = data["main"]

    city_label.config(text=f"City: {data['name']}")
    desc_label.config(text=f"Description: {data['weather'][0]['description'].title()}")
    temp_label.config(text=f"Temperature: {main['temp']} °C")
    min_label.config(text=f"Min Temp: {main['temp_min']} °C")
    max_label.config(text=f"Max Temp: {main['temp_max']} °C")
    pressure_label.config(text=f"Pressure: {main['pressure']} hPa")


# --- UI Window ---
root = tk.Tk()
root.title("SkyCast")
root.geometry("350x330")
root.configure(bg="#222222")

title = tk.Label(root, text="SkyCast", fg="cyan", bg="#222222",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

# --- Dropdown + Typing ---
cities = ["Mumbai","Delhi","Pune","Bangalore","Hyderabad","Chennai",
          "Kolkata","Jaipur","London","Tokyo","New York"]

city_var = tk.StringVar()
city_box = ttk.Combobox(root, textvariable=city_var, values=cities, width=25)
city_box.pack(pady=5)
city_box.set("Mumbai")

# --- Button ---
btn = ttk.Button(root, text="Get Weather", command=fetch_weather)
btn.pack(pady=8)

# --- Result Box ---
box = tk.Frame(root, bg="#333333")
box.pack(pady=10, padx=10, fill="x")

city_label = tk.Label(box, text="City: —", bg="#333333", fg="white")
city_label.pack(pady=3)

desc_label = tk.Label(box, text="Description: —", bg="#333333", fg="white")
desc_label.pack(pady=3)

temp_label = tk.Label(box, text="Temperature: — °C", bg="#333333", fg="cyan")
temp_label.pack(pady=3)

min_label = tk.Label(box, text="Min Temp: — °C", bg="#333333", fg="white")
min_label.pack(pady=3)

max_label = tk.Label(box, text="Max Temp: — °C", bg="#333333", fg="white")
max_label.pack(pady=3)

pressure_label = tk.Label(box, text="Pressure: — hPa", bg="#333333", fg="white")
pressure_label.pack(pady=3)

root.mainloop()
