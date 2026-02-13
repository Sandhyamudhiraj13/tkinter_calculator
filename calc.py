import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("320x450")
root.resizable(False, False)
root.configure(bg="#222")

# Entry field
entry = tk.Entry(root, font=("Times New Roman", 24),
                 bg="#1c1c1c", fg="white",
                 bd=0, justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=20, padx=10, ipady=10)

# ---------------- Functions ---------------- #

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# --------------- Buttons ---------------- #

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "C", "+"
]

row = 1
col = 0

for button in buttons:
    if button == "C":
        action = clear
        bg_color = "red"
    else:
        action = lambda x=button: click(x)
        bg_color = "#333"

    tk.Button(root, text=button,
              font=("Arial", 18),
              bg=bg_color,
              fg="white",
              bd=0,
              command=action
              ).grid(row=row, column=col, padx=5, pady=5, ipadx=10, ipady=15)

    col += 1
    if col == 4:
        col = 0
        row += 1

# Equal Button
tk.Button(root, text="=",
          font=("Arial", 18),
          bg="green",
          fg="white",
          bd=0,
          command=calculate
          ).grid(row=row, column=0, columnspan=4, padx=5, pady=10, ipadx=10, ipady=15)

root.mainloop()