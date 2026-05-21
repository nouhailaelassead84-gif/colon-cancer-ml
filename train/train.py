import pandas as pd
import numpy as np
import joblib
import os

from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression

# -----------------------
# CONFIGURATION
# -----------------------
GENES = ['M63391', 'T62947', 'D14812', 'T51250', 'H66976', 'X55362']

DATA_PATH = "/app/data/coloncancerdataset.csv"
MODEL_DIR = "/models"

def train():
    print("Chargement des données...")

    # Vérification fichier
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Dataset introuvable : {DATA_PATH}")

    # Charger dataset
    df = pd.read_csv(DATA_PATH)

    # Features / Target
    X = df[GENES]
    y = df["Class"]

    # Encoding label
    le = LabelEncoder()
    y = le.fit_transform(y)

    # Standardisation
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Modèle
    print("Entraînement du modèle...")
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_scaled, y)

    # Création dossier models
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Sauvegarde
    joblib.dump(model, os.path.join(MODEL_DIR, "model.pkl"))
    joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.pkl"))
    joblib.dump(le, os.path.join(MODEL_DIR, "label_encoder.pkl"))

    print("Modèle et artefacts sauvegardés dans /models")

if __name__ == "__main__":
    train()