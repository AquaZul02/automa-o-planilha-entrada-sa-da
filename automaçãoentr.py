import customtkinter as ctk
import pandas as pd
import datetime

# use a single path variable for reading and writing
csv_path = r"/home/joao/Área de trabalho/testes de pythom/placaspandas.csv"
qrteste = pd.read_csv(csv_path, sep=",")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def enter(event):
    # compute timestamp at the moment of processing
    data = datetime.datetime.now()
    texto = qr.get("1.0", "end-1c").strip().lower()
    mask = (qrteste['placas'].str.strip().str.lower() == texto)
    qr.delete("1.0", "end")
    if mask.any():
        idx = qrteste.index[mask][0]
        entrada_val = qrteste.loc[idx, 'entrada']
        if pd.isna(entrada_val) or str(entrada_val).strip().lower() == "nan" or str(entrada_val).strip() == "":
            # Marca entrada
            qrteste['entrada'] = qrteste['entrada'].astype(str)
            qrteste.loc[idx, 'entrada'] = data.strftime("%d/%m/%Y %H:%M:%S")
            print("Entrada registrada")
        else:
            # Marca saída
            qrteste['saida'] = qrteste['saida'].astype(str)
            qrteste.loc[idx, 'saida'] = data.strftime("%d/%m/%Y %H:%M:%S")
            print("Saída registrada")
        
        qrteste.to_csv(csv_path, index=False)

        
    

#tela 1
leitorqr = ctk.CTk()
leitorqr.geometry("700x650")
leitorqr.title("qr placa")

info = ctk.CTkLabel(leitorqr, text="leia o QR code placa aqui")
info.pack(pady=20)

qr = ctk.CTkTextbox(leitorqr, width=600, height=400, corner_radius=10)
qr.pack(pady=20)

qr.bind("<Return>", enter)

leitorqr.mainloop()
