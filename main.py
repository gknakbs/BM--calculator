import tkinter as tk

#ilk etapta fonksiyon oluşturuyoryz try bloğu içerisinde
def calculate_bmi():
    try:
        weight = float(bmi_entry.get())       # kilo
        height_cm = float(bmi_entry1.get())   # boy cm
        height_m = height_cm / 100            # metreye çevir
        bmi = weight / (height_m ** 2)        # BMI hesaplama

        if bmi < 18.5: ### if blokları içerisinde sonuçu yazdırıyoruz.
            result_label.config(text="Your BMI is,Under weight")
        if bmi < 25:
            result_label.config(text="Your BMI is,Over weight")
        if bmi < 30:
            result_label.config(text="Your BMI is,Over height")
        else:
            result_label.config(text="Your BMI is, OBEZZZ")
    except ValueError:
        result_label.config(text="Please enter valid numbers!")

windows = tk.Tk()
windows.title("BMI Calculator")
windows.minsize(400, 300)

center_frame = tk.Frame(windows)
center_frame.place(relx=0.5, rely=0.5, anchor="center")

# Weight
tk.Label(center_frame, text="Enter Your Weight KG").pack(pady=10)
bmi_entry = tk.Entry(center_frame, width=15, justify='center')
bmi_entry.pack(pady=10)

# Height
tk.Label(center_frame, text="Enter Your Height CM").pack(pady=10)
bmi_entry1 = tk.Entry(center_frame, width=15, justify='center')
bmi_entry1.pack(pady=10)

# Button
my_button = tk.Button(center_frame, text="Calculate", command=calculate_bmi)
my_button.pack(pady=20)

# Result label
result_label = tk.Label(center_frame, text="")
result_label.pack(pady=10)

windows.mainloop()
