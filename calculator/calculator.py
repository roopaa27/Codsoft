import tkinter as tk

text_field = ""

def key_pressed(key):
    global text_field
    try:
        if key == "=":
            total = str(eval(text_field))  # calculating and then converting to string to display result
            result.config(state=tk.NORMAL) 
            result.delete(1.0, tk.END)
            result.insert(tk.END, total)
            result.config(state=tk.DISABLED)  #disabling because it should not effect the result 
            text_field = ""  # empty the textfield
        elif key == "C":
            result.config(state=tk.NORMAL)
            result.delete(1.0, tk.END)
            result.config(state=tk.DISABLED)
            text_field = ""
        else:
            text_field += key
            result.config(state=tk.NORMAL)
            result.insert(tk.END, key)
            result.config(state=tk.DISABLED)
    except:
        result.config(state=tk.NORMAL)
        result.delete(1.0, tk.END)
        result.insert(tk.END, "Error")
        result.config(state=tk.DISABLED)
        text_field = ""

def on_key_press(event):
    if event.keysym == "Return":
        key_pressed("=")
        return
    elif event.keysym == "BackSpace":
        global text_field
        if text_field:
            text_field = text_field[:-1]
            result.config(state=tk.NORMAL)
            result.delete(1.0, tk.END)
            result.insert(tk.END, text_field)
            result.config(state=tk.DISABLED)
        return
    else:
        key = event.char
        key_list = "0123456789.+-*/=Cc"
        if key in key_list:  # Allow these keys
            key_pressed(key.upper() if key == "c" else key)

window = tk.Tk()
window.title("Calculator")
window.geometry("600x700")
heading = tk.Label(text="CALCULATOR", font=("Arial", 25, "bold"))  # Fixed typo: Ariel -> Arial
heading.pack(pady=20)

main_frame = tk.Frame(window, bg="#303030")
main_frame.pack()

result = tk.Text(main_frame, font=("Arial", 20), width=25, height=2, bg="light gray", state=tk.DISABLED)  # Make read-only
result.pack(side=tk.TOP, padx=9, pady=9)

keys_frame = tk.Frame(main_frame)
keys_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))

one_key = tk.Button(keys_frame, text="1", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("1"))
one_key.grid(row=1, column=0, sticky='nsew')

two_key = tk.Button(keys_frame, text="2", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("2"))
two_key.grid(row=1, column=1, sticky='nsew')

three_key = tk.Button(keys_frame, text="3", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("3"))
three_key.grid(row=1, column=2, sticky='nsew')

addit_key = tk.Button(keys_frame, text="+", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("+"))
addit_key.grid(row=1, column=3, sticky='nsew')

four_key = tk.Button(keys_frame, text="4", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("4"))
four_key.grid(row=2, column=0, sticky='nsew')

five_key = tk.Button(keys_frame, text="5", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("5"))
five_key.grid(row=2, column=1, sticky='nsew')

six_key = tk.Button(keys_frame, text="6", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("6"))
six_key.grid(row=2, column=2, sticky='nsew')

sub_key = tk.Button(keys_frame, text="-", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("-"))
sub_key.grid(row=2, column=3, sticky='nsew')

seven_key = tk.Button(keys_frame, text="7", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("7"))
seven_key.grid(row=3, column=0, sticky='nsew')

eight_key = tk.Button(keys_frame, text="8", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("8"))
eight_key.grid(row=3, column=1, sticky='nsew')

nine_key = tk.Button(keys_frame, text="9", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("9"))
nine_key.grid(row=3, column=2, sticky='nsew')

mul_key = tk.Button(keys_frame, text="*", font=("Arial", 15, "bold"), width=9, height=3, command=lambda: key_pressed("*"))
mul_key.grid(row=3, column=3, sticky='nsew')

zero_key = tk.Button(keys_frame, text="0", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("0"))
zero_key.grid(row=4, column=0, sticky='nsew')

point_key = tk.Button(keys_frame, text=".", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("."))
point_key.grid(row=4, column=1, sticky='nsew')

equal_key = tk.Button(keys_frame, text="=", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("="))
equal_key.grid(row=4, column=2, sticky='nsew')

div_key = tk.Button(keys_frame, text="/", font=("Arial", 15), width=9, height=3, command=lambda: key_pressed("/"))
div_key.grid(row=4, column=3, sticky='nsew')

clear_key = tk.Button(keys_frame, text="C", font=("Arial", 15), width=36, height=3, command=lambda: key_pressed("C"))
clear_key.grid(row=5, column=0, columnspan=4, sticky='nsew', pady=3)

window.bind("<Key>", on_key_press)
window.focus_set()  # tells window to focus on key presses

window.mainloop()
