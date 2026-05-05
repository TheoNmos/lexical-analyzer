import tkinter as tk
from tkinter import scrolledtext

from reconhecedor import analisar_entrada


class AplicacaoReconhecedor(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("reconhecedor de linguagem regular")
        self.geometry("820x520")
        self.minsize(640, 420)

        self._configurar_interface()

    def _configurar_interface(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        self.campo_entrada = scrolledtext.ScrolledText(self, height=10, wrap=tk.WORD)
        self.campo_entrada.grid(row=0, column=0, padx=10, pady=(10, 6), sticky="nsew")

        botoes = tk.Frame(self)
        botoes.grid(row=1, column=0, padx=10, pady=4, sticky="e")

        botao_analisar = tk.Button(botoes, text="analisar", command=self.analisar)
        botao_analisar.pack(side=tk.LEFT, padx=(0, 8))

        botao_limpar = tk.Button(botoes, text="limpar", command=self.limpar)
        botao_limpar.pack(side=tk.LEFT)

        rotulo_tokens = tk.Label(self, text="Tokens", anchor="w")
        rotulo_tokens.grid(row=2, column=0, padx=10, pady=(4, 0), sticky="nw")

        self.campo_saida = scrolledtext.ScrolledText(self, height=10, wrap=tk.WORD)
        self.campo_saida.grid(row=2, column=0, padx=10, pady=(24, 10), sticky="nsew")
        self.campo_saida.configure(state=tk.DISABLED)

    def analisar(self):
        texto = self.campo_entrada.get("1.0", tk.END)
        tokens = analisar_entrada(texto)

        self.campo_saida.configure(state=tk.NORMAL)
        self.campo_saida.delete("1.0", tk.END)
        self.campo_saida.insert(tk.END, "\n".join(tokens))
        self.campo_saida.configure(state=tk.DISABLED)

    def limpar(self):
        self.campo_entrada.delete("1.0", tk.END)
        self.campo_saida.configure(state=tk.NORMAL)
        self.campo_saida.delete("1.0", tk.END)
        self.campo_saida.configure(state=tk.DISABLED)


if __name__ == "__main__":
    app = AplicacaoReconhecedor()
    app.mainloop()
