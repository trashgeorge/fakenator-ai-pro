import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# ----------------------------
# LIMPAR TEXTO
# ----------------------------
def limpar_texto(texto):
    texto = str(texto).lower()
    texto = re.sub(r"http\S+", "", texto)
    texto = re.sub(r"[^a-zà-ú0-9\s]", "", texto)
    return texto

# ----------------------------
# DATA AUGMENTATION
# ----------------------------
def aumentar_dados(textos):
    novos = []

    for t in textos:
        t = str(t)

        novos.append(t)
        novos.append("Notícia: " + t)
        novos.append(t.replace("governo", "autoridades"))
        novos.append(t.replace("economia", "mercado"))
        novos.append(t.replace("presidente", "líder"))

    return novos

# ----------------------------
# CARREGAR CSV
# ----------------------------
fake = pd.read_csv("fake.csv")
true = pd.read_csv("true.csv")

# garantir coluna correta
fake = fake.rename(columns={"text": "text"})
true = true.rename(columns={"text": "text"})

# ----------------------------
# LIMPAR
# ----------------------------
fake["text"] = fake["text"].apply(limpar_texto)
true["text"] = true["text"].apply(limpar_texto)

# ----------------------------
# AUMENTAR DADOS
# ----------------------------
fake_texts = aumentar_dados(fake["text"].tolist())
true_texts = aumentar_dados(true["text"].tolist())

fake = pd.DataFrame({"text": fake_texts, "label": 1})
true = pd.DataFrame({"text": true_texts, "label": 0})

# ----------------------------
# BALANCEAR
# ----------------------------
min_size = min(len(fake), len(true))
fake = fake.sample(min_size)
true = true.sample(min_size)

data = pd.concat([fake, true])

# ----------------------------
# TREINO
# ----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    data["text"], data["label"], test_size=0.2, random_state=42
)

# 🔥 TF-IDF MELHORADO
vectorizer = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    stop_words="english"
)

X_train_vec = vectorizer.fit_transform(X_train)

# 🔥 MODELO MAIS FORTE
model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

# ----------------------------
# AVALIAÇÃO
# ----------------------------
X_test_vec = vectorizer.transform(X_test)
accuracy = model.score(X_test_vec, y_test)

print(f"🎯 Acurácia: {accuracy:.2f}")

# ----------------------------
# SALVAR
# ----------------------------
joblib.dump(model, "modelo_fake_news.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("✅ Modelo treinado com dataset melhorado!")