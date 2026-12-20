import threading
import tkinter as tk
from yapay_zeka import analiz_et

def calistir():
    metin = girdi.get("1.0", "end").strip()
    if not metin:
        return
    buton.config(state="disabled", text="Analiz ediliyor...")
    cikti.delete("1.0", "end")

    def islem():
        try:
            sonuc = analiz_et(metin)
            yazi = "\n".join(f"{t} = {', '.join(k) if k else 'Yok'}" for t, k in sonuc.items())
        except Exception as e:
            yazi = f"Hata: {e}"
        pencere.after(0, lambda: (cikti.insert("end", yazi), buton.config(state="normal", text="Analiz Et")))

    threading.Thread(target=islem, daemon=True).start()

pencere = tk.Tk()
pencere.title("Sözcük Türü Analizi (Bilge-9B ile)")
pencere.configure(bg="#1e1e1e")

girdi = tk.Text(pencere, height=5, width=60, bg="#2b2b2b", fg="#ffffff", insertbackground="white")
girdi.pack(padx=10, pady=10)

buton = tk.Button(pencere, text="Analiz Et", command=calistir, bg="#0e639c", fg="white")
buton.pack()

cikti = tk.Text(pencere, height=10, width=60, bg="#2b2b2b", fg="#dcdcaa")
cikti.pack(padx=10, pady=10)

pencere.mainloop()
