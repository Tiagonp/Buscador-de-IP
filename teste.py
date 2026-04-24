import customtkinter as ctk

ctk.set_appearance_mode("light")  # FORÇA LIGHT MODE (corrige bug no Mac)

app = ctk.CTk()
app.geometry("600x400")
app.title("Teste UI")

label = ctk.CTkLabel(app, text="Scanner Intelbras")
label.pack(pady=20)

entry = ctk.CTkEntry(app, width=300)
entry.pack(pady=10)

button = ctk.CTkButton(app, text="Buscar")
button.pack(pady=10)

textbox = ctk.CTkTextbox(app, width=400, height=200)
textbox.pack(pady=20)

app.mainloop()