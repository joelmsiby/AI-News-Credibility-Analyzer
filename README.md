# 📰 AI-Powered News Credibility Analyzer

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/) [![Streamlit](https://img.shields.io/badge/Streamlit-1.53-red)](https://streamlit.io/) [![GenAI](https://img.shields.io/badge/GenAI-Gemini-orange)](https://developers.generativeai.google/) [![License](https://img.shields.io/badge/License-MIT-green)](./LICENSE)

## 📌 Project Overview
An **AI-powered news analysis tool** that classifies articles as **Fake** or **Real** (binary classification) using a Logistic Regression model with TF–IDF features, and provides a human-readable explanation and summary using Google Gemini.

This project was developed as part of a learning/portfolio project to demonstrate how classical NLP models can be combined with generative AI for explainability.

---

## 📋 Table of Contents
1. [Features](#features)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Usage](#usage)
5. [Retraining the Model](#retraining-the-model)
6. [Model Performance](#model-performance)
7. [Contributing](#contributing)
8. [Security & Contact](#security--contact)
9. [License](#license)

---

## 🚀 Features
- **Real-time Prediction**: Classifies news articles quickly with an interpretable model.
- **Explainable AI (XAI)**: Uses Google Gemini (`gemini-2.5-flash`) to generate concise explanations and summaries.
- **Confidence Score**: Displays probability-based confidence for predictions.
- **Lightweight**: Small, fast Logistic Regression model suitable for demos and prototypes.

---

## ⚙️ Installation
Requirements: **Python 3.11+**. It's recommended to use a virtual environment.

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/AI-News-Credibility-Analyzer.git
cd AI-News-Credibility-Analyzer

# Create and activate virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🔧 Configuration
Create a `.env` file (this repo includes `.env` in `.gitignore`). You can copy the provided example:

```bash
copy .env.example .env   # Windows
cp .env.example .env     # Mac/Linux
```

Contents of `.env.example`:

```env
GEMINI_API_KEY=your_api_key_here
```

> Note: Keep your API keys secret. Do not commit `.env` to source control.

---

## 🧪 Usage
Run the Streamlit app locally:

```bash
streamlit run app.py
```

Open the page in your browser and paste an article into the text box, then click **Analyze**. The app will show prediction (Fake/Real), a confidence score, and an AI-generated explanation and summary.

Include a short example input and expected output here (or a screenshot) to help users get started.

---

## 🔁 Retraining the Model
To retrain or inspect training steps, see `notebooks/training.ipynb`.
Steps summary:
1. Open `notebooks/training.ipynb`.
2. Run the cells to preprocess data, train the TF-IDF + Logistic Regression pipeline, and evaluate.
3. The trained artifacts (`classifier.pkl`, `vectorizer.pkl`) will be written to `model/`.

---

## 📊 Model Performance
Trained on the ISOT Fake News Dataset.
- Algorithm: Logistic Regression
- Vectorization: TF–IDF
- Typical test accuracy (example run): **98.8%** (see `notebooks/training.ipynb` for details)

> ⚠️ Disclaimer: Results depend on the dataset and preprocessing. Use this tool as an aid, not an authoritative source. Always verify important claims with reliable sources.

---

## 🤝 Contributing
Contributions are welcome — please open issues or pull requests for bugs, feature requests, or improvements. Add tests and keep changes small and focused.

---

## 🔒 Security & Contact
If you discover a security vulnerability, please contact the repository owner by opening a private issue or emailing the maintainer (add contact info here).

---

## 📜 License
This project is licensed under the MIT License — see the [LICENSE](./LICENSE) file for details.
