import requests

API_URL = "http://127.0.0.1:1234/v1/completions"
MODEL_ADI = "talha-bilge-9b-base-q8_0"  # LM Studio'da görünen API model kimliği

FEW_SHOT_ORNEKLER = """Aşağıdaki Türkçe cümlelerdeki her kelimenin sözcük türünü (İsim, Sıfat, Zamir, Zarf, Fiil, Edat, Bağlaç, Ünlem) sırayla yaz.

Metin: Küçük çocuklar bahçede sessizce oynadı ve eve döndü.
Küçük: Sıfat
çocuklar: İsim
bahçede: İsim
sessizce: Zarf
oynadı: Fiil
ve: Bağlaç
eve: İsim
döndü: Fiil
---
Metin: Eyvah! Sıcak çay yeni gömleğime döküldü.
Eyvah: Ünlem
Sıcak: Sıfat
çay: İsim
yeni: Sıfat
gömleğime: İsim
döküldü: Fiil
---
Metin: O, bu eski defteri kardeşi için sakladı ama sonra verdi.
O: Zamir
bu: Sıfat
eski: Sıfat
defteri: İsim
kardeşi: İsim
için: Edat
sakladı: Fiil
ama: Bağlaç
sonra: Zarf
verdi: Fiil
---
Metin: Düşünmeden konuşma, yoksa kırılan kalpler kolayca düzelmez.
Düşünmeden: Zarf
konuşma: Fiil
yoksa: Bağlaç
kırılan: Sıfat
kalpler: İsim
kolayca: Zarf
düzelmez: Fiil
---
Metin: Aferin! Rüzgâr gibi koşan bu sporcu bizimdir ve ödül onun hakkıdır.
Aferin: Ünlem
Rüzgâr: İsim
gibi: Edat
koşan: Sıfat
bu: Sıfat
sporcu: İsim
bizimdir: Zamir
ve: Bağlaç
ödül: İsim
onun: Zamir
hakkıdır: İsim
---
Metin: Her akşam bir kitap okumak, evin içinde oturup dinlenmek güzeldir.
Her: Sıfat
akşam: İsim
bir: Sıfat
kitap: İsim
okumak: İsim
evin: İsim
içinde: İsim
oturup: Zarf
dinlenmek: İsim
güzeldir: Sıfat
---
"""

TUR_ESLEME = {
    "isim": "İsim",
    "sıfat": "Sıfat",
    "zamir": "Zamir",
    "zarf": "Zarf",
    "fiil": "Fiil",
    "edat": "Edat",
    "bağlaç": "Bağlaç",
    "ünlem": "Ünlem",
}

def kelimeleri_ayir(metin: str) -> list[str]:
    temiz = []
    for parca in metin.split():
        kelime = parca.strip(".,!?;:\"'()[]{}-—")
        if kelime:
            temiz.append(kelime)
    return temiz

def analiz_et(metin: str) -> dict[str, list[str]]:
    kelimeler = kelimeleri_ayir(metin)
    gruplar = {tur: [] for tur in TUR_ESLEME.values()}
    prompt = f"{FEW_SHOT_ORNEKLER}Metin: {metin.strip()}\n"

    for kelime in kelimeler:
        istek_prompt = f"{prompt}{kelime}:"
        payload = {
            "model": MODEL_ADI,
            "prompt": istek_prompt,
            "temperature": 0.0,
            "max_tokens": 6,
            "repeat_penalty": 1.0,
            "stop": ["\n", "---"],
        }
        yanit = requests.post(API_URL, json=payload, timeout=60)
        yanit.raise_for_status()

        ham_tur = yanit.json()["choices"][0]["text"].strip().split()[0]
        anahtar = ham_tur.replace("İ", "i").replace("I", "ı").lower().strip(".,;:")
        etiket = TUR_ESLEME.get(anahtar, "İsim")

        gruplar[etiket].append(kelime)
        prompt += f"{kelime}: {etiket}\n"

    return gruplar

if __name__ == "__main__":
    print("Çıkmak için 'q' yaz.\n")
    while True:
        girdi = input("Metin gir: ").strip()
        if girdi.lower() == "q":
            break
        if not girdi:
            continue
        sonuc = analiz_et(girdi)
        print()
        for tur, kelimeler in sonuc.items():
            deger = ", ".join(kelimeler) if kelimeler else "Yok"
            print(f"{tur} = {deger}")
        print("-" * 30 + "\n")
