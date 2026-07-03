import customtkinter 
import secrets

def SenhasFortes():

    b = int(label.get())
  
    token = secrets.token_urlsafe(b)
    #limpa a tela
    tela.delete("1.0", "end")
    #insere a informação
    tela.insert("1.0",token)

janela = customtkinter.CTk()
janela.geometry("200x200") 

texto = customtkinter.CTkLabel(janela, text = "Quantidade de digitos")
texto.pack(padx=2, pady=2, ancho="w")

label = customtkinter.CTkEntry(janela, width=100, height=30)
label.pack(padx=2, pady=2, anchor="w")

botao = customtkinter.CTkButton(janela, text="Gerar",  width=50, height=30, command=SenhasFortes)
botao.pack(padx=2, pady=2, anchor="w")

tela = customtkinter.CTkTextbox(janela, width=150, height=20)
tela.pack(padx=2, pady=10, anchor="w")

janela.mainloop()