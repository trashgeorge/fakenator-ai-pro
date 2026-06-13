import streamlit as st
import requests
from bs4 import BeautifulSoup
import re
import joblib
from urllib.parse import urlparse
import matplotlib.pyplot as plt

# ----------------------------
# CONFIG
# ----------------------------
st.set_page_config(page_title="Fakenator AI PRO", page_icon="🧠")

st.title("🧠 Fakenator AI PRO")
st.caption("IA + Explicabilidade Visual")

# ----------------------------
# CARREGAR MODELO
# ----------------------------
@st.cache_resource
def carregar_modelo():
    model = joblib.load("modelo_fake_news.pkl")
    vectorizer = joblib.load("vectorizer.pkl")
    return model, vectorizer

model, vectorizer = carregar_modelo()

# ----------------------------
# STOPWORDS
# ----------------------------
STOPWORDS = set([
    "de","a","o","que","e","do","da","em","um","para","com",
    "não","uma","os","no","se","na","por","mais","as","dos",
    "como","mas","foi","ao","ele","das","tem","à","seu","sua",
    "ou","ser","quando","muito","há","nos","já","está","eu",
    "também","só","pelo","pela","até","isso","ela","entre",
    "sobre","nova"
])

# ----------------------------
# SITES CONFIÁVEIS
# ----------------------------
CONFIAVEIS = {
    "g1.globo.com": 0.1,
    "uol.com.br": 0.1,
    "estadao.com.br": 0.1,
    "folha.uol.com.br": 0.1,
    "bbc.com": 0.1,
    "cnn.com": 0.1,
    "cnnbrasil.com.br": 0.1,
    "reuters.com": 0.1
}

# ----------------------------
# LIMPAR TEXTO
# ----------------------------
def limpar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r"http\S+", "", texto)
    texto = re.sub(r"[^a-zà-ú0-9\s]", "", texto)
    return texto

# ----------------------------
# EXTRAIR CONTEÚDO
# ----------------------------
def extrair_conteudo(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, headers=headers, timeout=5)

        soup = BeautifulSoup(r.text, "html.parser")

        titulo = soup.title.string if soup.title else ""
        paragrafos = soup.find_all("p")

        texto = " ".join([p.get_text() for p in paragrafos if len(p.get_text()) > 40])
        conteudo = titulo + " " + texto

        if len(conteudo) < 100:
            return None

        return conteudo[:5000]

    except:
        return None

# ----------------------------
# ANALISAR FONTE
# ----------------------------
def analisar_fonte(url):
    dominio = urlparse(url).netloc.lower().replace("www.", "")

    if dominio in CONFIAVEIS:
        return CONFIAVEIS[dominio], f"Fonte confiável: {dominio}"

    return 0.4, f"Fonte não verificada: {dominio}"

# ----------------------------
# IA
# ----------------------------
def prever_fake(texto):
    texto_limpo = limpar_texto(texto)
    vec = vectorizer.transform([texto_limpo])
    return model.predict_proba(vec)[0][1]

# ----------------------------
# XAI
# ----------------------------
def explicar_predicao(texto):

    texto_limpo = limpar_texto(texto)
    vec = vectorizer.transform([texto_limpo])

    feature_names = vectorizer.get_feature_names_out()
    coef = model.coef_[0]

    palavras = list(set(texto_limpo.split()))

    contribuicoes = []

    for palavra in palavras:

        if palavra in STOPWORDS:
            continue

        if palavra in feature_names:
            idx = list(feature_names).index(palavra)
            peso = coef[idx]

            if abs(peso) > 0.2:
                contribuicoes.append((palavra, peso))

    contribuicoes = sorted(contribuicoes, key=lambda x: abs(x[1]), reverse=True)

    return contribuicoes[:5]

# ----------------------------
# DESTACAR TEXTO
# ----------------------------
def destacar_texto(texto, contribuicoes):

    texto_html = texto

    for palavra, peso in contribuicoes:
        cor = "#ff4d4d" if peso > 0 else "#4CAF50"

        texto_html = re.sub(
            f"\\b({palavra})\\b",
            f"<span style='background-color:{cor}; color:white; padding:2px; border-radius:4px;'>\\1</span>",
            texto_html,
            flags=re.IGNORECASE
        )

    return texto_html

# ----------------------------
# GRÁFICO
# ----------------------------
def grafico_importancia(contribuicoes):

    palavras = [p[0] for p in contribuicoes]
    pesos = [p[1] for p in contribuicoes]

    plt.figure()
    plt.barh(palavras, pesos)
    plt.xlabel("Impacto")
    plt.title("Influência das Palavras")

    return plt

# ----------------------------
# EXPLICAÇÃO INTELIGENTE
# ----------------------------
def gerar_explicacao_avancada(score, contribuicoes):

    fake = [p for p, w in contribuicoes if w > 0]
    real = [p for p, w in contribuicoes if w < 0]

    if score > 0.6:
        base = "O sistema identificou padrões de desinformação"
    elif score < 0.4:
        base = "O conteúdo apresenta características confiáveis"
    else:
        base = "O conteúdo apresenta sinais mistos"

    explicacao = [base]

    if fake:
        explicacao.append(f"Risco aumentado por: {', '.join(fake)}")

    if real:
        explicacao.append(f"Confiabilidade reforçada por: {', '.join(real)}")

    return explicacao

# ----------------------------
# ANÁLISE
# ----------------------------
def analisar(texto, url=None):

    explicacoes = []
    texto_limpo = limpar_texto(texto)

    if "mundo vai acabar" in texto_limpo:
        return 0.95, 0.9, ["Afirmação absurda detectada"]

    score_modelo = prever_fake(texto)
    explicacoes.append(f"IA: {score_modelo:.2f}")

    ajuste = 0

    if url:
        score_fonte, exp = analisar_fonte(url)
        explicacoes.append(exp)

        ajuste += -0.15 if score_fonte < 0.2 else 0.15

    for c in ["urgente", "chocante"]:
        if c in texto_limpo:
            ajuste += 0.1
            explicacoes.append(f"Clickbait: {c}")

    score = min(max(score_modelo + ajuste, 0), 1)
    confianca = abs(0.5 - score) * 2

    return score, confianca, explicacoes

# ----------------------------
# UI
# ----------------------------
entrada = st.text_area("📝 Cole uma notícia ou link:")

if st.button("🔍 Analisar"):

    if not entrada.strip():
        st.warning("Digite algo!")
        st.stop()

    url = entrada if entrada.startswith("http") else None

    if url:
        st.info("🔗 Analisando link...")
        texto = extrair_conteudo(url)
        if not texto:
            st.error("Erro ao acessar conteúdo")
            st.stop()
    else:
        texto = entrada

    score, confianca, explicacoes = analisar(texto, url)

    st.divider()

    if score > 0.6:
        st.error(f"🚨 Fake ({score*100:.1f}%)")
    elif score > 0.4:
        st.warning(f"⚠️ Suspeito ({score*100:.1f}%)")
    else:
        st.success(f"✅ Confiável ({(1-score)*100:.1f}%)")

    st.write(f"📊 Confiança: {confianca*100:.1f}%")

    st.subheader("🧠 Sistema")
    for e in explicacoes:
        st.write(f"- {e}")

    top = explicar_predicao(texto)

    st.subheader("🎨 Texto destacado")
    st.markdown(destacar_texto(texto, top), unsafe_allow_html=True)

    st.subheader("📊 Impacto")
    st.pyplot(grafico_importancia(top))

    st.subheader("🧠 Explicação")
    for e in gerar_explicacao_avancada(score, top):
        st.write(f"- {e}")

st.divider()
st.caption("Fakenator AI PRO • nível avançado")