import  tkinter as tk
window = tk.Tk()
window.title("Викторина")
window.geometry("600x600")
window.config(background="black")

questions = [
    'Столица Казахстана?',
    '2+2 = ?',
    'Какая планета самая большая'
]

title = tk.Label(window, text="мини-викторина",font=("Arial", 25),background="pink")
title.pack()

question = tk.Label(window, text="Столица Казахстана?", font=('Arial', 25),background="white")
question.pack(pady=40)


result = tk.Label(window, text="выбери правельный ответ", font=('Arial', 25),background="white")
result.pack(pady=40)

def check_one():
    result.config(text="правильно")
def check_two():
    result.config(text="не правильно")
def check_three():
    result.config(text="не правильно")

button1 = tk.Button(window, text="Астана", command=check_one, font=("Arial", 16), background="yellow")
button1.pack(pady=20)

button2 = tk.Button(window, text="Алмата",command=check_two, font=("Arial", 16), background="yellow")
button2.pack(pady=20)

button3 = tk.Button(window, text="Шымкент", command=check_three,font=("Arial", 16), background="yellow")
button3.pack(pady=20)










window.mainloop()
