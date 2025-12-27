# 📚 LGS Türkçe Soru Bankası

<div align="center">

![Turkish](https://img.shields.io/badge/Language-Turkish-red)
![Questions](https://img.shields.io/badge/Questions-1548-blue)
![Years](https://img.shields.io/badge/Years-2018--2025-green)
![Python](https://img.shields.io/badge/Python-3.8+-yellow)

**MEB LGS Türkçe Soruları - NLP ve Soru Üretimi İçin**

</div>

---

## 🎯 Proje Hakkında

Bu proje, **T.C. Millî Eğitim Bakanlığı (MEB)** tarafından yayınlanan **Liselere Geçiş Sınavı (LGS)** Türkçe sorularını içeren kapsamlı bir veri seti ve soru üretim sistemidir.

### ✨ Özellikler

- 📝 **1548 soru** (387 orijinal + 1161 augmented)
- 📅 **7 akademik yıl** kapsamı (2018-2025)
- 🤖 **Fine-tuned GPT-2** Türkçe model
- 🎯 **4 seçenekli** çoktan seçmeli format
- 📊 Train/Val/Test split hazır

---

## 📁 Proje Yapısı

```
lgs-question-generator/
├── 📊 data/                      # VERİ SETİ
│   ├── processed/                # İşlenmiş veriler
│   │   ├── train.json            # Eğitim seti (1238 soru)
│   │   ├── val.json              # Doğrulama seti (155 soru)
│   │   └── test.json             # Test seti (155 soru)
│   └── augmented/                # Augmented veriler
│       └── lgs_augmented.json    # Tam dataset (1548 soru)
│
├── 🤖 models/                    # MODEL DOSYALARI
│   └── gpt2-turkish/             # Fine-tuned GPT-2 model
│       ├── config.json
│       ├── tokenizer.json
│       └── model.safetensors     # (~3GB, .gitignore'da)
│
├── 🔧 scripts/                   # ÜRETİCİ ARAÇLAR
│   ├── data_preparation.py       # Veri hazırlama
│   └── kaggle_ultimate.py        # PDF'den soru çıkarma
│
├── 📓 notebooks/                 # JUPYTER NOTEBOOKLARI
│   └── lgs_question_generation.ipynb
│
├── 📖 docs/                      # DÖKÜMANTASYON
│   ├── COLAB_REHBERI.md
│   └── DATASET_RAPORU.md
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 🚀 Kurulum

```bash
# Repo'yu klonla
git clone https://github.com/RAhsencicek/lgs-turkce-soru-bankasi.git
cd lgs-question-generator

# Virtual environment oluştur
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Bağımlılıkları yükle
pip install -r requirements.txt
```

---

## 💻 Kullanım

### Veri Setini Yükleme

```python
import json

# Eğitim setini yükle
with open('data/processed/train.json', 'r', encoding='utf-8') as f:
    train_data = json.load(f)['questions']

print(f"Toplam soru: {len(train_data)}")

# Örnek soru
sample = train_data[0]
print(f"Soru: {sample['soru_metni'][:200]}...")
print(f"Doğru Cevap: {sample['dogru_cevap']}")
```

### Model ile Soru Üretme

```python
from transformers import GPT2LMHeadModel, GPT2Tokenizer

# Modeli yükle
model = GPT2LMHeadModel.from_pretrained('./models/gpt2-turkish')
tokenizer = GPT2Tokenizer.from_pretrained('./models/gpt2-turkish')

# Soru üret
prompt = "Aşağıdaki cümlede boş bırakılan yere"
inputs = tokenizer(prompt, return_tensors="pt")
outputs = model.generate(**inputs, max_length=200)
print(tokenizer.decode(outputs[0]))
```

---

## 📊 Veri Seti İstatistikleri

| Metrik | Değer |
|--------|-------|
| Toplam Soru | 1548 |
| Orijinal MEB | 387 |
| Augmented | 1161 |
| Eğitim Seti | 1238 |
| Doğrulama Seti | 155 |
| Test Seti | 155 |

---

## 🎓 Kullanım Alanları

- 🤖 **Soru Üretimi**: Fine-tuned model ile yeni sorular üret
- 📊 **Metin Sınıflandırma**: Konu/zorluk tahmin modelleri
- 📖 **Eğitim Araçları**: LGS hazırlık uygulamaları
- 🧠 **Dil Modelleri**: Türkçe anlama benchmarkları

---

## 📜 Kaynak

- **Kurum**: T.C. Millî Eğitim Bakanlığı
- **Birim**: Ölçme, Değerlendirme ve Sınav Hizmetleri Genel Müdürlüğü
- **Augmentation**: Gemini 2.0 Flash API ile paraphrase

---

## 📄 Lisans

Bu proje eğitim ve araştırma amaçlı kullanım için hazırlanmıştır.

---

<div align="center">

**Anahtar Kelimeler**: `LGS` `Türkçe` `NLP` `Soru Üretimi` `GPT-2` `Dataset`

*R. Ahsen Çiçek tarafından oluşturulmuştur.*

</div>
