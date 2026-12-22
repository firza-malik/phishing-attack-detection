# 🛡️ AI Phishing Detection System

An AI-powered web application that analyzes a submitted website URL and estimates whether it may be associated with phishing activity. The project combines a trained Artificial Neural Network (ANN) model with URL-based feature extraction and a Streamlit interface.

> **Important:** This is an educational machine-learning project and a decision-support tool. Its predictions are not a guarantee that a website is safe or malicious. Always verify suspicious links using trusted security tools.

## ✨ Features

- **URL analysis:** Enter a website URL for a model-based assessment.
- **URL feature extraction:** Extracts URL characteristics such as length and the occurrence of selected special characters and tokens.
- **ANN inference:** Loads a trained Keras model to generate a phishing score.
- **Preprocessing:** Applies the saved scaler before prediction.
- **Interactive interface:** Provides a Streamlit interface with a visual scan state and result indicators.
- **Training notebook:** Includes a Jupyter Notebook for exploring the model development workflow.

## 🧰 Tech Stack

| Area | Technology |
|---|---|
| Language | Python |
| Web interface | Streamlit |
| Deep learning | TensorFlow / Keras |
| Data processing | NumPy |
| Preprocessing artifact | Joblib |
| Model development | Jupyter Notebook |

## 📁 Repository Structure

```text
phishing-attack-detection/
├── app.py                     # Streamlit application
├── phishing-detection.ipynb   # Model development notebook
├── phishing_ann_model.keras   # Trained ANN model
├── scaler.save                # Saved feature scaler
├── .gitignore
└── README.md
```

The dataset file is excluded from Git by the repository's `.gitignore`. If you want to reproduce model training, make sure you have the required dataset and review the notebook for its expected filename and format.

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/firza-malik/phishing-attack-detection.git
cd phishing-attack-detection
```

### 2. Create and activate a virtual environment

**Windows (Command Prompt):**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install streamlit numpy joblib tensorflow scikit-learn
```

### 4. Run the application

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal. Open that URL in your browser to use the application.

## 🔍 How It Works

1. The user enters a website URL in the Streamlit interface.
2. The application extracts URL-based characteristics, including URL length and counts of selected characters or tokens.
3. The extracted feature vector is passed through the saved scaler.
4. The scaled features are supplied to the trained ANN model.
5. The model returns a score that the application interprets as a phishing probability.
6. The app compares that score with the configured decision threshold and displays the result.

### Current decision threshold

The application currently uses a threshold of **0.30**:

- Score **≥ 0.30**: displayed as **Potential Phishing Threat**.
- Score **< 0.30**: displayed as **No Phishing Threat Detected**.

The score is model output, not a verified security rating. A low score does not prove that a website is safe.

## 🧪 Model and Preprocessing Notes

The repository includes the trained model (`phishing_ann_model.keras`) and preprocessing artifact (`scaler.save`). The application currently constructs a 111-element feature vector using 12 URL-derived values followed by zero-padding before applying the scaler.

For reliable results, the feature extraction logic, feature order, vector size, and scaler must remain consistent with the preprocessing used during model training. Review the notebook before retraining or changing the inference pipeline.

## ⚠️ Limitations & Responsible Use

- URL-only analysis can miss phishing pages that use legitimate-looking or newly registered domains.
- A model may produce false positives and false negatives.
- Model predictions depend on the quality and representativeness of the training data.
- The current feature extractor uses a limited set of URL characteristics; it does not perform live domain reputation checks, DNS analysis, webpage inspection, or threat-intelligence lookups.
- Do not enter private, internal, or sensitive URLs into a public deployment unless you understand how the application handles that data.
- Avoid opening suspicious links. The safest approach is to inspect them with trusted security services or in an isolated environment.

## 🛣️ Potential Improvements

- Add a dependency lock file with tested package versions.
- Add input validation and URL normalization.
- Evaluate the model using precision, recall, F1-score, confusion matrix, and a held-out test set.
- Add explainability to show which URL characteristics influenced a prediction.
- Add unit tests for feature extraction and prediction handling.
- Add screenshots or a short demo recording of the application.

## 👩‍💻 Author

**Firza Malik**

- GitHub: [@firza-malik](https://github.com/firza-malik)

---

If you find this project useful, consider giving the repository a ⭐.
