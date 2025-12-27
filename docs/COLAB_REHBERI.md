# 🚀 Google Colab Kullanım Rehberi

Bu rehber, LGS Soru Üretim Modelini Colab'da çalıştırmanız için adım adım talimatlar içerir.

---

## Adım 1: Dosyaları Google Drive'a Yükle

1. **Google Drive'ı aç:** [drive.google.com](https://drive.google.com)

2. **Yeni klasör oluştur:**
   ```
   My Drive/
   └── LGS-Model/
       ├── data/
       └── notebooks/
   ```

3. **Dosyaları yükle:**
   
   | Lokal Dosya | Drive Konumu |
   |-------------|--------------|
   | `data/processed/train.json` | `LGS-Model/data/train.json` |
   | `data/processed/val.json` | `LGS-Model/data/val.json` |
   | `data/processed/test.json` | `LGS-Model/data/test.json` |
   | `notebooks/lgs_question_generation.ipynb` | `LGS-Model/notebooks/` |

---

## Adım 2: Colab'da Notebook'u Aç

1. **Google Colab'a git:** [colab.research.google.com](https://colab.research.google.com)

2. **Dosya > Open notebook > Google Drive** seç

3. **LGS-Model/notebooks/lgs_question_generation.ipynb** dosyasını aç

---

## Adım 3: GPU'yu Etkinleştir

1. Menüden: **Runtime > Change runtime type**

2. **Hardware accelerator:** `T4 GPU` seç (veya varsa `A100`)

3. **Save** tıkla

> ⚡ GPU olmadan eğitim çok yavaş olur!

---

## Adım 4: Drive'ı Bağla

Notebook'un **ilk hücresinden sonra** bu kodu ekle ve çalıştır:

```python
# Google Drive'ı bağla
from google.colab import drive
drive.mount('/content/drive')

# Veri dizinini ayarla
DATA_DIR = "/content/drive/MyDrive/LGS-Model/data"
```

> 🔑 İzin isterse "Allow" tıkla

---

## Adım 5: Hücreleri Sırayla Çalıştır

| Bölüm | Ne Yapıyor | Süre |
|-------|-----------|------|
| 1. Kurulum | Kütüphaneleri yükler | ~2 dk |
| 2. Veri Yükleme | JSON dosyalarını okur | ~10 sn |
| 3. Model Hazırlama | mT5 modelini indirir | ~3 dk |
| 4. Eğitim | Modeli eğitir | ~30-60 dk |
| 5. Soru Üretimi | Yeni sorular üretir | ~1 dk |
| 6. Değerlendirme | BLEU/ROUGE hesaplar | ~5 dk |

> 💡 **İpucu:** `Shift+Enter` ile hücreleri tek tek çalıştır

---

## Adım 6: Sonuçları Kontrol Et

Eğitim bittikten sonra şunları kontrol et:

### Beklenen Çıktılar:
```
📊 Değerlendirme Sonuçları:
========================================
BLEU Score: 12.50  (>10 iyi)
ROUGE-1:    0.35   (>0.25 iyi)
ROUGE-2:    0.15   (>0.10 iyi)
ROUGE-L:    0.28   (>0.20 iyi)
```

### Üretilen Soru Örneği:
```
Soru: Aşağıdaki cümlelerden hangisinde...

A) ...
B) ...
C) ...
D) ...

Doğru Cevap: B
```

---

## Adım 7: Modeli Kaydet

Eğitim başarılıysa modeli Drive'a kaydet:

```python
# Modeli Drive'a kopyala
!cp -r ./lgs-mt5-final /content/drive/MyDrive/LGS-Model/

print("✅ Model kaydedildi!")
```

---

## ⚠️ Sık Karşılaşılan Sorunlar

| Sorun | Çözüm |
|-------|-------|
| `CUDA out of memory` | Batch size'ı 4'ten 2'ye düşür |
| `FileNotFoundError` | Drive path'ini kontrol et |
| `Runtime disconnected` | Sayfayı yenile, checkpoint'tan devam et |
| Eğitim çok yavaş | GPU aktif mi kontrol et |

---

## 📞 Yardım

Sorun yaşarsan:
1. Hata mesajını kopyala
2. Hangi adımda olduğunu belirt
3. Bana sor!

---

**Tahmini Toplam Süre:** ~1-1.5 saat (GPU ile)
