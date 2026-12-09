import customtkinter as ctk

import main as mn

class App(ctk.CTk):
    
    def __init__(self):
        super().__init__()
        self.geometry("600x500")
        self.title("Kontakku v2")
        self.kontak = mn.KelolaKontak()

        self.button = ctk.CTkButton(self,command = self.kontak.tambah_kontak)

app = App()
app.mainloop()

