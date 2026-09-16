import streamlit as st
import numpy as np
import joblib
import re
import time
from tensorflow.keras.models import load_model


# load model and scaler
model = load_model("phishing_ann_model.keras")
scaler = joblib.load("scaler.save")


# feature extraction

def extract_features(url):
    features = [
        len(url),
        url.count('.'),
        url.count('-'),
        url.count('@'),
        url.count('?'),
        url.count('%'),
        url.count('='),
        url.count('/'),
        url.count('www'),
        url.count('http'),
        1 if re.search(r'\d', url) else 0,
        1 if url.startswith("https") else 0
    ]
    while len(features) < 111:
        features.append(0)
    return np.array(features).reshape(1, -1)


st.set_page_config(
    page_title="Dark AI Phishing Detection",
    page_icon="🛡️",
    layout="centered"
)


st.markdown("""
<style>

/* ===== BACKGROUND ===== */
body, .main {
    background:
        radial-gradient(circle at 15% 20%, rgba(0,255,255,0.08), transparent 40%),
        radial-gradient(circle at 85% 80%, rgba(0,128,255,0.08), transparent 45%),
        linear-gradient(180deg, #010101, #0b0b0b);
    animation: bgMove 16s infinite alternate;
    color: #e5e7eb;
    font-family: 'Courier New', Courier, monospace;
}

@keyframes bgMove {
    0% {background-position: 0% 0%;}
    100% {background-position: 100% 100%;}
}

/* ===== FLOATING CYBER ORBS ===== */
.orb {
    position: fixed;
    width: 220px;
    height: 220px;
    border-radius: 50%;
    filter: blur(120px);
    z-index: -1;
    animation: float 10s infinite alternate;
}

.orb.cyan { background: #00ffff; top: 18%; left: 8%; }
.orb.blue { background: #0ea5e9; bottom: 18%; right: 12%; }

@keyframes float {
    from { transform: translateY(0px); }
    to { transform: translateY(-80px); }
}

/* ===== TITLE ===== */
.title {
    text-align: center;
    font-size: 50px;
    font-weight: 900;
    letter-spacing: 2px;
    background: linear-gradient(90deg, #0ea5e9, #22d3ee);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* ===== SUBTITLE ===== */
.subtitle {
    text-align: center;
    color: #9ca3af;
    margin-bottom: 45px;
}

/* ===== CARD ===== */
.card {
    background: rgba(1, 5, 20, 0.9);
    border-radius: 22px;
    padding: 38px;
    box-shadow:
        0 0 100px rgba(0,255,255,0.15),
        inset 0 0 40px rgba(14,165,233,0.08);
    border: 1px solid rgba(14,165,233,0.25);
}

/* ===== INPUT ===== */
input {
    background: #010101 !important;
    color: #f9fafb !important;
    border: 1px solid #0ea5e9 !important;
    font-size: 17px !important;
}

/* ===== BUTTON ===== */
.stButton > button {
    background: linear-gradient(90deg, #0ea5e9, #22d3ee);
    color: white;
    font-size: 18px;
    padding: 14px;
    border-radius: 16px;
    width: 100%;
    transition: all 0.35s ease;
}

.stButton > button:hover {
    transform: scale(1.06);
    box-shadow: 0 0 35px rgba(14,165,233,0.85);
}

/* ===== SCAN ANIMATION ===== */
.scan-wave {
    height: 6px;
    width: 100%;
    background: linear-gradient(90deg, transparent, #22d3ee, transparent);
    animation: scan 1s infinite;
    margin: 20px 0;
}

@keyframes scan {
    0% {opacity: 0;}
    50% {opacity: 1;}
    100% {opacity: 0;}
}

/* ===== RESULTS ===== */
.safe {
    color: #22c55e;
    font-size: 28px;
    font-weight: 900;
}

.danger {
    color: #ef4444;
    font-size: 28px;
    font-weight: 900;
    animation: pulse 1.2s infinite;
}

@keyframes pulse {
    0% {text-shadow: 0 0 10px rgba(239,68,68,0.4);}
    50% {text-shadow: 0 0 30px rgba(239,68,68,0.9);}
    100% {text-shadow: 0 0 10px rgba(239,68,68,0.4);}
}

/* ===== OPEN BUTTON ===== */
.open-btn {
    margin-top: 16px;
    background: linear-gradient(90deg, #00ffff, #22d3ee);
    color: black;
    padding: 12px 28px;
    border-radius: 16px;
    border: none;
    font-size: 16px;
    cursor: pointer;
    font-weight: bold;
}

/* ===== FOOTER ===== */
.footer {
    text-align: center;
    margin-top: 50px;
    color: #9ca3af;
    font-size: 14px;
}

</style>

<div class="orb cyan"></div>
<div class="orb blue"></div>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("<div class='title'>AI PHISHING DETECTION SYSTEM</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'> Cyber + AI Threat Analyzer</div>",
    unsafe_allow_html=True
)


# MAIN CARD

st.markdown("<div class='card'>", unsafe_allow_html=True)

url_input = st.text_input(
    "Website URL",
    placeholder="https://example.com"
)

scan = st.button("Scan URL")

if scan:
    if url_input.strip() == "":
        st.error("Please enter a valid URL")
    else:
        st.markdown("<div class='scan-wave'></div>", unsafe_allow_html=True)

        with st.spinner("Running AI analysis..."):
            time.sleep(1.5)
            features = extract_features(url_input)
            features_scaled = scaler.transform(features)
            probability = model.predict(features_scaled)[0][0]

        threshold = 0.3
        st.markdown("---")

        if probability >= threshold:
            st.markdown("<div class='danger'>PHISHING THREAT DETECTED</div>", unsafe_allow_html=True)
            st.write(f"Threat Probability: **{probability*100:.2f}%**")
            st.warning("This website may steal sensitive information.")
        else:
            st.markdown("<div class='safe'>WEBSITE IS SAFE</div>", unsafe_allow_html=True)
            st.write(f"Safety Confidence: **{(1-probability)*100:.2f}%**")

            # ✅ OPEN WEBSITE BUTTON
            st.markdown(
                f"""
                <a href="{url_input}" target="_blank">
                    <button class="open-btn">Open Website</button>
                </a>
                """,
                unsafe_allow_html=True
            )

        st.progress(float(probability))

st.markdown("</div>", unsafe_allow_html=True)


st.markdown("""
<div class="footer">
AI Phishing Detection System <br>
Developed by <b>Firza Ghouri</b>
</div>
""", unsafe_allow_html=True)
