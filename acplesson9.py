import tkinter as tk

window = tk.Tk()
window.title("Password Strength")

label = tk.Label(window, text="Enter Password:")
label.pack()

def check_password():
    password = entry.get()
    score = 0

    if len(password) >= 8:
        score += 4

    if any(c.isalpha() for c in password):
        score += 2

    if any(c.isdigit() for c in password):
        score += 2

    if any(not c.isalnum() for c in password):
        score += 2

    result.config(text="Strength: " + str(score) + "/10")

entry = tk.Entry(window, show="*")
entry.pack()

button = tk.Button(window, text="Check Strength", command=check_password)
button.pack()

result = tk.Label(window, text="Strength: ")
result.pack()

window.mainloop()