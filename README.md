# 🧬 Colon Cancer Prediction Web App (Flask + ML + Docker)

## 📌 Description du projet

Ce projet est une application web basée sur le Machine Learning permettant de prédire la présence ou non d’un cancer du côlon à partir de l’expression de plusieurs gènes.

Le système est déployé avec **Flask** et conteneurisé avec **Docker** afin de garantir une exécution portable et reproductible.

---

## 🎯 Objectif

- Charger un modèle de Machine Learning entraîné
- Prendre en entrée des valeurs de gènes
- Normaliser les données avec un scaler
- Prédire la classe (Cancer / Non Cancer)
- Fournir une API web avec Flask

---

## 🧠 Technologies utilisées

- Python 3.10
- Flask (API web)
- Scikit-learn (Machine Learning)
- NumPy (manipulation des données)
- Joblib / Pickle (sauvegarde modèle)
- Docker (conteneurisation)
- HTML (interface simple)

---

## 📊 Dataset

Le modèle est entraîné sur un dataset contenant des expressions génétiques :

Exemple de features :
- M63391
- T62947
- D14812
- T51250
- H66976
- X55362

---

## ⚙️ Pipeline du projet

### 1. Préparation des données
- Nettoyage des données
- Encodage des labels
- Normalisation avec StandardScaler

### 2. Entraînement du modèle
- Algorithme : Logistic Regression
- Validation avec accuracy et matrice de confusion

### 3. Sauvegarde
- Model → `model.pkl`
- Scaler → `scaler.pkl`

### 4. API Flask
- Chargement du modèle
- Réception des données JSON
- Prédiction en temps réel

### 5. Déploiement Docker
- Containerisation de l’application
- Exécution sur port 5000

---

## 🚀 Lancer le projet

### 🔹 Avec Docker

```bash
docker compose up --build deploy