from tkinter import *

def calc(kelvin_entry, celsius_entry, fahr_entry, error_entry):
    celsius_entry.delete(0, END)
    fahr_entry.delete(0, END)
    error_entry.delete(0, END)
    kelvin_entry.config(bg="white")

    input_str = kelvin_entry.get().strip()

    if input_str == "":
        error_entry.insert(0, "cannot be blank (something must be entered)")
        kelvin_entry.config(bg="#fee2e2")
        return

    try:
        kelvin = float(input_str)
    except ValueError:
        error_entry.insert(0, "Must be a number")
        kelvin_entry.config(bg="#fee2e2")
        return

    if kelvin == 0:
        error_entry.insert(0, "cannot be zero")
        kelvin_entry.config(bg="#fee2e2")
        return

    if kelvin < 0:
        error_entry.insert(0, "cannot be negative")
        kelvin_entry.config(bg="#fee2e2")
        return

    celsius = kelvin - 273.15
    fahrenheit = (9 / 5) * (kelvin - 273) + 32

    celsius_entry.insert(0, f"{celsius:.2f}")
    fahr_entry.insert(0, f"{fahrenheit:.2f}")

def clear_all(kelvin_entry, celsius_entry, fahr_entry, error_entry):
    kelvin_entry.delete(0, END)
    celsius_entry.delete(0, END)
    fahr_entry.delete(0, END)
    error_entry.delete(0, END)
    kelvin_entry.config(bg="white")

def createwinmain():
    winmain = Tk()
    winmain.geometry('760x480')
    winmain.configure(bg='#f8fafc')          
    winmain.title("Temperature Converter")
    winmain.resizable(False, False)

    title = Label(winmain,
                  font=("Helvetica", 28, "bold"),
                  text="Temperature conversion",
                  fg="#0f172a",
                  bg="#f8fafc")
    title.grid(row=0, column=0, columnspan=3, pady=35)
    return winmain

def create_kelvin(winmain):
    lbl = Label(winmain,
                font=("Helvetica", 15, "bold"),
                text="Kelvin:",
                fg="#0f172a",
                bg="#f8fafc")
    lbl.grid(row=1, column=0, padx=40, pady=12, sticky="e")

    txt = Entry(winmain, width=26, font=("Helvetica", 16),
                bg="white", fg="#0f172a",
                relief="solid", bd=1, highlightthickness=2,
                highlightbackground="#e2e8f0", highlightcolor="#3b82f6")
    txt.grid(row=1, column=1, padx=15, pady=12, sticky="w")
    return lbl, txt

def create_celsius(winmain):
    lbl = Label(winmain,
                font=("Helvetica", 15, "bold"),
                text="Celsius:",
                fg="#0f172a",
                bg="#f8fafc")
    lbl.grid(row=2, column=0, padx=40, pady=12, sticky="e")

    txt = Entry(winmain, width=26, font=("Helvetica", 16),
                bg="white", fg="#0f172a",
                relief="solid", bd=1, highlightthickness=2,
                highlightbackground="#e2e8f0", highlightcolor="#3b82f6")
    txt.grid(row=2, column=1, padx=15, pady=12, sticky="w")
    return lbl, txt

def create_fahrenheit(winmain):
    lbl = Label(winmain,
                font=("Helvetica", 15, "bold"),
                text="Fahrenheit:",
                fg="#0f172a",
                bg="#f8fafc")
    lbl.grid(row=3, column=0, padx=40, pady=12, sticky="e")

    txt = Entry(winmain, width=26, font=("Helvetica", 16),
                bg="white", fg="#0f172a",
                relief="solid", bd=1, highlightthickness=2,
                highlightbackground="#e2e8f0", highlightcolor="#3b82f6")
    txt.grid(row=3, column=1, padx=15, pady=12, sticky="w")
    return lbl, txt

def create_error_message(winmain):
    lbl = Label(winmain,
                font=("Helvetica", 15, "bold"),
                text="Error message:",
                fg="#0f172a",
                bg="#f8fafc")
    lbl.grid(row=4, column=0, padx=40, pady=12, sticky="e")

    txt = Entry(winmain, width=26, font=("Helvetica", 16),
                bg="white", fg="#0f172a",
                relief="solid", bd=1, highlightthickness=2,
                highlightbackground="#e2e8f0", highlightcolor="#3b82f6")
    txt.grid(row=4, column=1, padx=15, pady=12, sticky="w")
    return lbl, txt

def create_buttons(winmain, kelvin_txt, celsius_txt, fahr_txt, error_txt):
    calc_btn = Button(winmain,
                      font=("Helvetica", 16, "bold"),
                      text="CALC",
                      bg="#10b981",
                      fg="white",
                      relief="flat",
                      activebackground="#0ea76f",
                      width=14,
                      command=lambda: calc(kelvin_txt, celsius_txt, fahr_txt, error_txt))
    calc_btn.grid(row=5, column=0, pady=30, padx=15)

    clear_btn = Button(winmain,
                       font=("Helvetica", 16, "bold"),
                       text="CLEAR",
                       bg="#ef4444",
                       fg="white",
                       relief="flat",
                       activebackground="#dc2626",
                       width=14,
                       command=lambda: clear_all(kelvin_txt, celsius_txt, fahr_txt, error_txt))
    clear_btn.grid(row=5, column=1, pady=30, padx=15)

    quit_btn = Button(winmain,
                      font=("Helvetica", 16, "bold"),
                      text="QUIT",
                      fg="white",
                      bg="#64748b",
                      relief="flat",
                      activebackground="#475569",
                      width=14,
                      command=quit)
    quit_btn.grid(row=5, column=2, pady=30, padx=15)

def main():
    win = createwinmain()

    kel_lbl, kel_txt = create_kelvin(win)
    cel_lbl, cel_txt = create_celsius(win)
    fah_lbl, fah_txt = create_fahrenheit(win)
    err_lbl, err_txt = create_error_message(win)

    create_buttons(win, kel_txt, cel_txt, fah_txt, err_txt)

    win.mainloop()

if __name__ == "__main__":
    main()
