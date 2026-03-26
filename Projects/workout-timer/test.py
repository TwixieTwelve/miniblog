import customtkinter as ctk

# Задаём тему и цвет
ctk.set_appearance_mode("dark")      # "dark" или "light"
ctk.set_default_color_theme("blue")  # "blue", "green", "dark-blue"

root = ctk.CTk()          # главное окно
root.title("Таймер")      # заголовок окна
root.geometry("400x300")  # размер окна

# Виджет: метка
label = ctk.CTkLabel(root, text="Привет, это customtkinter!", font=("Arial", 18))
label.pack(pady=20)  # pady — отступы сверху/снизу

# Виджет: кнопка
def on_click():
    label.configure(text="Кнопка нажата!")

btn = ctk.CTkButton(root, text="Нажми меня", command=on_click)
btn.pack(pady=10)

root.mainloop()