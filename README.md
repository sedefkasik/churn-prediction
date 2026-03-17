# 📉 Müşteri Churn Tahmini | Customer Churn Prediction

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3-orange?logo=scikit-learn)
![Status](https://img.shields.io/badge/Status-Tamamlandı-brightgreen)

Bir telekomünikasyon şirketinin müşterilerinin **churn (hizmet bırakma)** olasılığını makine öğrenmesi yöntemleriyle tahmin eden end-to-end bir veri bilimi projesi.

---

## 📌 Proje Hakkında

Müşteri kaybı (churn), şirketler için ciddi bir gelir kaybı anlamına gelir. Bu projede:
- Gerçekçi sentetik müşteri verisi oluşturuldu
- Keşifsel veri analizi (EDA) yapıldı
- İki farklı ML modeli eğitildi ve karşılaştırıldı
- Sonuçlar görselleştirildi ve yorumlandı

---

## 📂 Proje Yapısı

```
churn_prediction/
│
├── data/
│   └── telecom_churn.csv        # 1000 müşteri verisi
│
├── notebooks/
│   └── churn_analysis.ipynb     # Ana analiz notebook'u
│
├── models/
│   ├── eda_plots.png            # EDA görselleri
│   └── model_results.png        # Model sonuç görselleri
│
├── src/
│   └── generate_data.py         # Veri üretme scripti
│
├── requirements.txt
└── README.md
```

---

## 📊 Veri Seti

| Değişken | Açıklama |
|---|---|
| `tenure_months` | Müşterinin sistemde kaç ay kaldığı |
| `monthly_charges` | Aylık ödeme miktarı (USD) |
| `num_products` | Satın alınan ürün sayısı |
| `has_tech_support` | Teknik destek paketi var mı? |
| `contract_type` | Kontrat türü (Month-to-Month, One Year, Two Year) |
| `payment_method` | Ödeme yöntemi |
| `num_complaints` | Müşteri şikayet sayısı |
| `age` | Müşteri yaşı |
| `gender` | Cinsiyet |
| `churn` | **Hedef değişken** (0=Kaldı, 1=Ayrıldı) |

---

## 🤖 Kullanılan Modeller

| Model | ROC-AUC |
|---|---|
| Logistic Regression | ~0.88 |
| **Random Forest** ✅ | **~0.92** |

---

## 🔍 Temel Bulgular

- **Kontrat tipi** en kritik değişken; Month-to-Month müşteriler çok daha yüksek churn riski taşıyor
- **Uzun tenure** → Daha sadık müşteri
- **Şikayet sayısı** arttıkça churn olasılığı belirgin şekilde yükseliyor
- **Random Forest**, Logistic Regression'a kıyasla daha yüksek AUC sağladı

---

## 🚀 Kurulum & Çalıştırma

```bash
# 1. Repoyu klonla
git clone https://github.com/KULLANICI_ADIN/churn-prediction.git
cd churn-prediction

# 2. Bağımlılıkları yükle
pip install -r requirements.txt

# 3. (İsteğe bağlı) Veriyi yeniden oluştur
python src/generate_data.py

# 4. Notebook'u başlat
jupyter notebook notebooks/churn_analysis.ipynb
```

---

## 🛠️ Teknolojiler

- **Python 3.9+**
- **Pandas & NumPy** — Veri manipülasyonu
- **Matplotlib & Seaborn** — Görselleştirme
- **Scikit-learn** — Makine öğrenmesi modelleri

---

## 🔮 Geliştirme Fikirleri

- [ ] XGBoost / LightGBM modelleri eklemek
- [ ] Hyperparameter tuning (GridSearchCV)
- [ ] SMOTE ile sınıf dengesizliği gidermek
- [ ] Streamlit ile interaktif web arayüzü
- [ ] SHAP ile model açıklanabilirliği

---

## 👤 İletişim

**[Adın Soyadın]**  
📧 email@ornek.com  
🔗 [LinkedIn](https://linkedin.com)  
💻 [GitHub](https://github.com)

---

⭐ Bu projeyi faydalı bulduysan yıldız vermeyi unutma!
