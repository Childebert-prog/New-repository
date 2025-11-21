import streamlit as st
import hashlib
import requests
import os

# --- Load API URL from info2.txt ---
INFO_FILE = "info2.txt"

if not os.path.exists(INFO_FILE):
    st.error("❌ ERREUR : Le fichier info2.txt est introuvable. Place-le dans le même dossier que app.py.")
    st.stop()

with open(INFO_FILE, "r") as f:
    API_URL = f.read().strip()

# Check if URL looks valid
if not API_URL.startswith("http"):
    st.error("❌ ERREUR : L'URL dans info2.txt est invalide.")
    st.stop()

st.title("Commit & Reveal Application")

# --- Commit Phase ---
st.header("1. Commit Phase")

uni_id_commit = st.text_input("NEOMA ID (Commit Phase)")
number_commit = st.number_input("Number (0–100)", min_value=0, max_value=100, step=1)
nonce_commit = st.text_input("Nonce (password)", type="password")

if st.button("Commit"):
    preimage = f"{uni_id_commit}|{number_commit}|{nonce_commit}"
    commit_hash = hashlib.sha256(preimage.encode()).hexdigest()

    st.write("### Preimage:")
    st.code(preimage)

    st.write("### SHA-256 Hash:")
    st.code(commit_hash)

    payload = {"uni_id": uni_id_commit, "commit": commit_hash}

    try:
        response = requests.post(API_URL, json=payload)
        st.success(f"Commit sent successfully! Response: {response.text}")
    except Exception as e:
        st.error(f"Error sending commit: {e}")

# --- Reveal Phase ---
st.header("2. Reveal Phase")

uni_id_reveal = st.text_input("NEOMA ID (Reveal Phase)")
number_reveal = st.number_input("Number (0–100) (Reveal Phase)", min_value=0, max_value=100, step=1)
nonce_reveal = st.text_input("Nonce (Reveal Phase)", type="password")

if st.button("Reveal"):
    payload = {
        "uni_id": uni_id_reveal,
        "number": int(number_reveal),
        "nonce": nonce_reveal,
    }

    try:
        response = requests.post(API_URL, json=payload)
        st.success(f"Reveal sent successfully! Response: {response.text}")
    except Exception as e:
        st.error(f"Error sending reveal: {e}")

