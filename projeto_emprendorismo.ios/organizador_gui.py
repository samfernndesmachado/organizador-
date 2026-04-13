import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
from pathlib import Path

class OrganizadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🗂️ Organizador de Arquivos Pro")
        self.root.geometry("500x400")
        
        # Interface
        tk.Label(root, text="Organizador de Arquivos", font=("Arial", 16)).pack(pady=20)
        
        self.btn_selecionar = tk.Button(root, text="📁 Selecionar Pasta", 
                                       command=self.selecionar_pasta, 
                                       bg="#4CAF50", fg="white", font=("Arial", 12))
        self.btn_selecionar.pack(pady=10)
        
        self.label_pasta = tk.Label(root, text="Nenhuma pasta selecionada", 
                                   wraplength=450)
        self.label_pasta.pack(pady=10)
        
        self.btn_organizar = tk.Button(root, text="🚀 Organizar Agora!", 
                                      command=self.organizar, 
                                      bg="#2196F3", fg="white", font=("Arial", 12))
        self.btn_organizar.pack(pady=20)
        
        self.resultado = tk.Text(root, height=10, width=60)
        self.resultado.pack(pady=10)
    
    def selecionar_pasta(self):
        self.pasta_origem = filedialog.askdirectory()
        if self.pasta_origem:
            self.label_pasta.config(text=self.pasta_origem)
    
    def organizar(self):
        if not hasattr(self, 'pasta_origem'):
            messagebox.showerror("Erro", "Selecione uma pasta primeiro!")
            return
        
        tipos = {'.txt': '📄 Documentos', '.pdf': '📄 Documentos', 
                '.png': '🖼️ Imagens', '.jpg': '🖼️ Imagens', '.jpeg': '🖼️ Imagens'}
        
        self.resultado.insert(tk.END, "Iniciando organização...\n")
        self.root.update()
        
        for arquivo in os.listdir(self.pasta_origem):
            caminho_completo = os.path.join(self.pasta_origem, arquivo)
            if os.path.isfile(caminho_completo):
                nome, extensao = os.path.splitext(arquivo)
                extensao = extensao.lower()
                
                if extensao in tipos:
                    pasta_destino = os.path.join(self.pasta_origem, tipos[extensao])
                    os.makedirs(pasta_destino, exist_ok=True)
                    shutil.move(caminho_completo, pasta_destino)
                    self.resultado.insert(tk.END, f"✅ {arquivo} → {tipos[extensao]}\n")
                    self.root.update()
        
        self.resultado.insert(tk.END, "\n🎉 Organização concluída!")
        messagebox.showinfo("Sucesso", "Arquivos organizados com sucesso!")

if __name__ == "__main__":
    root = tk.Tk()
    app = OrganizadorApp(root)
    root.mainloop()
    