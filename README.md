# 🧠 Fakenator AI PRO

Sistema inteligente de detecção de Fake News utilizando Machine Learning, Processamento de Linguagem Natural (NLP) e IA Explicável (XAI).

---

## 📌 Sobre o Projeto

O Fakenator AI PRO foi desenvolvido para auxiliar usuários na identificação de possíveis notícias falsas por meio de Inteligência Artificial.

O sistema analisa textos e links de notícias, utilizando modelos de Machine Learning treinados com datasets reais e falsos para estimar a confiabilidade do conteúdo.

Além da classificação, o sistema explica os fatores que influenciaram a decisão da IA, tornando a análise mais transparente e compreensível.

---

## 🚀 Funcionalidades

✅ Classificação automática de notícias

✅ Análise de textos e links

✅ Extração automática de conteúdo web

✅ Avaliação de confiabilidade da fonte

✅ Detecção de padrões de clickbait

✅ IA Explicável (XAI)

✅ Destaque visual das palavras importantes

✅ Gráfico de impacto das palavras

✅ Interface moderna desenvolvida com Streamlit

---

## 🖼️ Capturas de Tela

### Tela Inicial

<img width="1919" height="910" alt="Home png" src="https://github.com/user-attachments/assets/2861c723-8293-4a28-8be8-a994937f8347" />


### Resultado da Análise

<img width="565" height="903" alt="Resultado 2 png" src="https://github.com/user-attachments/assets/c5717f14-aeba-41e1-bc0f-4980f9e4c21c" />


### Gráfico de Impacto

<img width="521" height="562" alt="Grafico png" src="https://github.com/user-attachments/assets/75085eb4-ee1a-45ef-81ec-b360dc7a653c" />

---

## 🛠️ Tecnologias Utilizadas

* Python
* Streamlit
* Scikit-Learn
* Pandas
* NumPy
* Requests
* BeautifulSoup
* Joblib
* Matplotlib

---

## 🧠 Como Funciona

1. O usuário informa um texto ou link.
2. O conteúdo é processado e limpo.
3. O modelo de Machine Learning realiza a classificação.
4. Camadas adicionais verificam:

   * Fonte da notícia
   * Possíveis padrões de clickbait
   * Características linguísticas
5. O sistema apresenta o resultado com explicações visuais.

---

## ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/trashgeorge/fakenator-ai-pro.git
```

Entre na pasta:

```bash
cd fakenator-ai-pro
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
streamlit run app.py
```

---

## 📂 Estrutura do Projeto

```text
fakenator-ai-pro/
│
├── app.py
├── train_model.py
├── modelo_fake_news.pkl
├── vectorizer.pkl
├── fake.csv
├── true.csv
├── requirements.txt
├── README.md
│
└── images/
    ├── home.png
    ├── resultado.png
    └── grafico.png
```

---

## 📈 Evolução do Projeto

### Versão 1

* Classificação básica de notícias

### Versão 2

* Treinamento com datasets reais
* Machine Learning

### Versão 3

* Análise de links
* Avaliação de fontes

### Versão 4 (Atual)

* IA Explicável (XAI)
* Destaque visual das palavras
* Gráfico de impacto
* Interface profissional

---

## 🔮 Melhorias Futuras

* Integração com APIs de fact-checking
* Uso de modelos BERT/Transformers
* Histórico de análises
* Dashboard analítico
* Aplicativo mobile

---

## 👨‍💻 Autor

Jorge Lucas Cruz Barbosa Oliveira

GitHub: https://github.com/trashgeorge

---

## 📄 Licença

Projeto acadêmico desenvolvido para fins educacionais.
