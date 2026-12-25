# Türkçe Sözcük Türü Analizi

Türkçe cümlelerdeki her kelimenin sözcük türünü (İsim, Sıfat, Zamir, Zarf, Fiil, Edat, Bağlaç, Ünlem) TÜBİTAK BİLGEM'in **Bilge-9B-base** modeliyle bulan bir araç. Model bilgisayarında, LM Studio üzerinden çalışır; internet ya da API anahtarı gerekmez.

**Built with Bilge** — https://bilge.gov.tr/license

## Nasıl çalışıyor?

Bilge-9B-base, sohbet için değil metin tamamlamak için eğitilmiş bir temel modeldir. Bu yüzden modele talimat vermek yerine doğru etiketlenmiş örnek cümleler gösteriliyor (few-shot prompting). Cümledeki her kelime için model sırayla bir kez çağrılıyor ve o kelimenin türünü tamamlıyor. Her etiket bir sonraki kelimenin istemine eklendiği için model cümle boyunca aynı kalıbı sürdürüyor. Sonuçlar tür tür gruplanarak gösteriliyor.

## Ekran görüntüleri

<img width="509" height="349" alt="image" src="https://github.com/user-attachments/assets/69c61f73-e2d9-43e2-ab7d-9d0fe692dedf" />

*Tkinter arayüzünde örnek bir cümlenin sözcük türlerine ayrılmış çıktısı.*

<img width="1116" height="241" alt="image" src="https://github.com/user-attachments/assets/e03c3b31-6cd5-4c29-8c62-cad22e01f722" />

*LM Studio üzerinden 1234 portunda çalışan yerel Bilge-9B-base sunucusu.*

## Dosyalar

- `yapay_zeka.py`: LM Studio sunucusuna bağlanır, few-shot örneklerini ve kelime kelime istekleri yönetir. Doğrudan çalıştırılırsa terminalden de kullanılabilir.
- `arayuz.py`: Tkinter ile yapılmış masaüstü arayüzü. Metni yazıp "Analiz Et"e basınca sonucu tür tür listeler.

## Kullanılan kütüphaneler

- `requests` — LM Studio yerel API'sine HTTP istekleri göndermek için
- `tkinter` — Masaüstü kullanıcı arayüzü için *(Python standart kütüphanesi)*
- `threading` — Analiz sırasında arayüzün donmasını önlemek için *(Python standart kütüphanesi)*

## Kurulum

1. **Modeli indir.** Model dosyası (yaklaşık 9,6 GB) bu depoda yok, Hugging Face'ten indir: [GGUF Q8_0 sürümü](https://huggingface.co/gorunmez/Talha-Bilge-9B-base-Q8_0) (orijinal model: [BILGEM-AI/Bilge-9B-base](https://huggingface.co/BILGEM-AI/Bilge-9B-base)).
2. **LM Studio'yu kur** ([lmstudio.ai](https://lmstudio.ai)), `.gguf` dosyasını modeller klasörüne `models/yayinci/model-adi/dosya.gguf` düzeninde koy, modeli yükle ve yerel sunucuyu başlat.
3. **Bağımlılığı kur** (Tkinter Python ile birlikte gelir):
   ```bash
   pip install -r requirements.txt
   ```
4. **Çalıştır:**
   ```bash
   python arayuz.py
   ```

Sunucu adresi ve model adı `yapay_zeka.py` başındaki `API_URL` ve `MODEL_ADI` değişkenlerinde (varsayılan: `http://127.0.0.1:1234/v1/completions`, `talha-bilge-9b-base-q8_0`). LM Studio'da portun ya da model kimliğin farklıysa oradan değiştir.

## Test sonuçları

[UD Turkish-BOUN](https://github.com/UniversalDependencies/UD_Turkish-BOUN) test setinin (`tr_boun-ud-test.conllu`) ilk cümlelerinden, 1000 kelimeye ulaşılana kadar 114 cümle kullanıldı (son cümle 1000. kelimede kesildi). UD etiketleri bu projedeki 8 türe çevrildi (isim ← NOUN, PROPN; sıfat ← ADJ, DET; zamir ← PRON; zarf ← ADV; fiil ← VERB; edat ← ADP; bağlaç ← CCONJ, SCONJ; ünlem ← INTJ). Kip almamış fiillerde fiilimsi biçimine bakıldı: sıfat-fiil → Sıfat, zarf-fiil → Zarf, isim-fiil → İsim. Noktalama ve bu tablonun dışında kalan etiketler (sayılar, yardımcı fiiller vb.) doğruluğa dahil edilmedi; 1000 sayısı yalnızca değerlendirilen kelimeleri gösterir.

**Genel doğruluk: 790 / 1000 = %79,0**

| Kategori | Doğru / Toplam | Doğruluk |
|---|---|---|
| İsim | 412 / 507 | %81,3 |
| Sıfat | 156 / 203 | %76,8 |
| Zamir | 18 / 26 | %69,2 |
| Zarf | 48 / 65 | %73,8 |
| Fiil | 97 / 122 | %79,5 |
| Edat | 20 / 32 | %62,5 |
| Bağlaç | 37 / 42 | %88,1 |
| Ünlem | 2 / 3 | %66,7 |

Ünlem, Edat ve Zamir gibi az örnekli kategorilerin yüzdeleri güvenilir bir ölçü değildir.

## Sınırlamalar

Model hata yapabilir ve bir kelimeyi yanlış etiketleyebilir. Beklenmeyen bir cevap verirse kelime İsim olarak kaydedilir. Devrik ve şiirsel cümlelerde günlük cümlelere göre daha çok hata yapar.

## Test ortamı

AMD Radeon RX 9060 XT (16 GB), LM Studio 0.4.31, Vulkan motoru, Bilge-9B-base (kendi dönüştürdüğüm GGUF Q8_0 sürümü).

## Lisans ve kaynaklar

- Kod: MIT
- Model: [Bilge-9B-base](https://huggingface.co/BILGEM-AI/Bilge-9B-base) (TÜBİTAK BİLGEM) — [TÜBİTAK Bilge Topluluk Lisansı](https://bilge.gov.tr/license)
- Test verisi: [UD Turkish-BOUN](https://github.com/UniversalDependencies/UD_Turkish-BOUN) (CC BY-SA 4.0), veri bu depoya dahil değildir.

Türk, U., Atmaca, F., Özateş, Ş. B., Berk, G., Bedir, S. T., Köksal, A., Başaran, B. Ö., Güngör, T., Özgür, A. (2022). Resources for Turkish dependency parsing: Introducing the BOUN Treebank and the BoAT annotation tool. *Language Resources and Evaluation*, 56(1), 259–307. https://doi.org/10.1007/s10579-021-09558-0

Bu proje bağımsız olarak geliştirilmiştir; TÜBİTAK veya TÜBİTAK BİLGEM ile herhangi bir resmî bağlantısı, ortaklığı ya da onayı yoktur.
