import joblib
import sklearn

model = joblib.load("models/socialpulse_model.pkl")

print("Model berhasil dimuat!")
print("Scikit-learn:", sklearn.__version__)

texts = [
    "Pelayanannya sangat bagus dan memuaskan",
    "Saya kecewa dengan produk ini",
    "Produknya biasa saja, tidak terlalu istimewa"
]

predictions = model.predict(texts)

for text, prediction in zip(texts, predictions):
    print(f"Teks: {text}")
    print(f"Prediksi: {prediction}")
    print("-" * 50)