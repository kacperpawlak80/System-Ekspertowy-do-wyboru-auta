import sys
import matplotlib
matplotlib.use('Agg')

import pandas as pd
from sklearn import tree
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
from sklearn import tree
import pydotplus
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
import matplotlib.image as pltimg
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk 
from pathlib import Path
df = pd.read_csv("data_autav4.csv", encoding='windows-1250',sep=";")

print(df.columns)
d = {'do_15_tys': 0, '15-30_tys': 1, 'pow_30_tys': 2}
df['BUDZET'] = df['BUDZET'].map(d)
d = {'Sedan': 0, 'Kombi': 1, 'Cabrio': 2, 'Coupe': 3, 'SUV': 4}
df['KAROSERIA'] = df['KAROSERIA'].map(d)
d = {'Diesel': 0, 'Benzyna': 1, 'B+LPG': 2}
df['PALIWO'] = df['PALIWO'].map(d)
#d = {'Audi 80 B4 1.9tdi 1994 8000zł': 0, 'Ford Mondeo mk3 2005 2.0 5000zł': 1, 'BMW E39 2.0 LPG 1996 11000zł': 2, 'Volkswagen Passat B5 FL 2004 1.9tdi 8500zł': 3, 'AUDI A4 B6 2002 1.8t 12000zł': 4,'Honda Accord 2004 2.0 LPG 12500zł': 5, 'Volvo c70 2.4d 2002 14900zł': 6, 'Opel Astra Bertone Cabrio 1.8 2001 14000zł': 7, 'Renault Megane 2.0 LPG 2006 14500zł': 8, 'BMW e46 2002 2.0d 13500zł': 9,'Hyundai Coupe 1.8 2002 8000zł': 10, 'Mercedes CLK 320 3.2 1999 13000zł': 11, 'Hyundai Tucson 2006 2.0d 10900zł': 12, 'Toyota RAV4 2.0 2003 12500zł': 13, 'Kia Sportage 4WD 2006 2.0 LPG 9000zł': 14,'Jaguar XJ 3.0d 2011 29900zł': 15, 'Toyota Camry 2.4 2007 26900zł': 16, 'Chevrolet Cruze 2012 2.0d 21900zł': 17, 'Ford Focus 1.6TDCI 2011 17000zł': 18, 'Renault Megane 1.6 2012 22900zł': 19,'Mazda 6 2.0+LPG 2009 23000zł': 20, 'Volkswagen Eos 2.0tdi 2008 24900zł': 21, 'Mazda MX5 1.6 2004 22000zł': 22, 'Peugeot 307cc 1.6+LPG 2011 20000zł': 23, 'Renault Laguna Coupe 2.0d 2009 18000zł': 24,'Fiat Coupe 2.0 Turbo 16V 1993 20000zł': 25, 'Alfa Romeo GT 3.2 V6 +LPG 2005 20000zł': 26, 'Nissan Quashkai 2.0d 2007 4x4 24500zł': 27, 'Mazda CX-7 2.3t 2007 24000zł': 28, 'Dacia Sandero 0.9+LPG 2016 28000zł': 29,'Peugeot 508 2.2d 2014 40000zł': 30, 'Mercedes S500L 5.5 2007 49000zł': 31, 'Fiat Tipo 1.4 + LPG 2020 35000zł': 32, 'Audi A6 C6 3.0TDI 2010 40000zł': 33, 'Skoda Octavia 2.0 2013 35500zł': 34,'Kia Ceed 1.6+LPG 2015 42000zł': 35, 'Audi A3 2.0 2016 40000zł': 36, 'BMW Seria 6 645 Ci 4.5 2005 35000zł': 37, 'Toyota MR2 1.8+LPG 2000 35000zł': 38, 'BMW Seria 1 120 2.0d 2011 42500zł': 39,'Hyundai Veloster 1.6 2013 35000zł': 40, 'Volkswagen Beetle 1.6+LPG 2014 42000zł': 41, 'Ford Kuga mk2 2.0d 2014 44900zł': 42, 'BMW X1 2014 2.0 45000zł': 43, 'Audi Q5 2010 2.0+LPG 40000zł': 44}
#df['WYBOR'] = df['WYBOR'].map(d)
print(df)

features = ['BUDZET', 'KAROSERIA', 'PALIWO']

X = df[features]
y = df['WYBOR']

dtree = DecisionTreeClassifier()
dtree = dtree.fit(X, y)



tree.plot_tree(dtree, feature_names=features)

data = tree.export_graphviz(dtree, out_file=None, feature_names=features)
graph = pydotplus.graph_from_dot_data(data)
graph.write_png('auta_decision_tree.png')

img=pltimg.imread('auta_decision_tree.png')
imgplot = plt.imshow(img)
plt.show()

#print(dtree.predict([[0, 0, 0]])) 

# GUI

def find_car():
    # Pobierz dane z formularza
    fact = {
        'budzet': budget_var.get(),
        'karoseria': body_var.get(),
        'silnik': engine_var.get(),
    }
    
    # Ustal predykcję na podstawie danych wprowadzonych przez użytkownika
    try:
        budget_map = {'15000': 0, '30000': 1, '30000+': 2}
        body_map = {'Sedan': 0, 'Kombi': 1, 'Cabrio': 2, 'Coupe': 3, 'SUV': 4}
        engine_map = {'Diesel': 0, 'Benzyna': 1, 'LPG': 2}

        # Mapowanie danych
        budget_val = budget_map.get(fact['budzet'])
        body_val = body_map.get(fact['karoseria'])
        engine_val = engine_map.get(fact['silnik'])

        # Jeśli jakieś pole nie jest wypełnione, przerwij
        if budget_val is None or body_val is None or engine_val is None:
            result_label.config(text="Wszystkie pola muszą być wypełnione.")
            return

        # Ustal wynik predykcji
        prediction = dtree.predict([[budget_val, body_val, engine_val]])
        
        # Znajdź samochód odpowiadający wybranemu wynikowi
        selected_car = df[df['WYBOR'] == prediction[0]].iloc[0]  # Wybór samochodu na podstawie predykcji
        image_path = selected_car['ZDJECIE']  # Ścieżka do zdjęcia
        car_description = selected_car['OPIS']  # Opis samochodu

        # Załaduj zdjęcie z pliku
        load_image(image_path)  # Załaduj zdjęcie auta na podstawie ścieżki

        # Wyświetl wynik predykcji w GUI wraz z opisem
        result_label.config(text=f"{prediction[0]}\nOpis: {car_description}")

    except Exception as e:
        result_label.config(text=f"Błąd: {e}")

def load_image(image_path):
    try:
        img = Image.open(image_path)
        img = img.resize((400, 250))  # Zmiana rozmiaru obrazu
        photo = ImageTk.PhotoImage(img)
        
        # Wyświetlenie obrazu w etykiecie
        image_label.config(image=photo)
        image_label.image = photo  # Zachowaj referencję do obrazu
    except Exception as e:
        image_label.config(text=f"Błąd ładowania obrazu: {e}") 

def clear():
    # Wyczyść wszystkie pola w formularzu
    budget_var.set('')  
    body_var.set('')  
    engine_var.set('') 
    result_label.config(text='')  # Wyczyść wynik
    image_label.config(image='')  # Wyczyść obraz
    
# Inicjalizacja GUI
root = tk.Tk()
root.title("System ekspercki wspomagający wybór auta")
root.geometry("1024x768")

# Load image background (optional, can be customized)
background_image = Image.open("background.png")  # Replace with your image file path
background_image = background_image.resize((1024, 768), Image.LANCZOS)
bg_image = ImageTk.PhotoImage(background_image)

# Background label
bg_label = tk.Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Set style for buttons, labels, etc.
style = ttk.Style()
style.configure("TButton", font=("Helvetica", 12), padding=10, background="#f69d97", foreground="black")
style.configure("TLabel", font=("Helvetica", 12), background="#f69d97", foreground="black")
style.configure("TCombobox", font=("Helvetica", 12), foreground="#333333", background="#ffffff")

# Selection fields (comboboxes for budget, body type, engine type)
ttk.Label(root, text="Określ swój maksymalny budżet").pack(pady=10)
budget_var = tk.StringVar()
ttk.Combobox(root, textvariable=budget_var, values=["15000", "30000", "30000+"]).pack(pady=5)

ttk.Label(root, text="Jaki typ karoserii preferujesz?").pack(pady=10)
body_var = tk.StringVar()
ttk.Combobox(root, textvariable=body_var, values=["Sedan", "Kombi", "Cabrio", "Coupe", "SUV"]).pack(pady=5)

ttk.Label(root, text="Jaki rodzaj paliwa Cię interesuje?").pack(pady=10)
engine_var = tk.StringVar()
ttk.Combobox(root, textvariable=engine_var, values=["Diesel", "Benzyna", "LPG"]).pack(pady=5)

# Search button
ttk.Button(root, text="Znajdź samochód", command=find_car).pack(pady=20)

# Clear button
ttk.Button(root, text="Wyczyść pole wyszukiwania", command=clear).pack(pady=10)

# Result field to display prediction result
result_label = tk.Label(root, text='', wraplength=400, justify="center", font=("Helvetica", 12), bg="#f69d97", fg="black")
result_label.pack(pady=20)

# Image label to display car image
image_label = tk.Label(root, bg="#f69d97")
image_label.pack(pady=10)

# Start the GUI application
root.mainloop()
