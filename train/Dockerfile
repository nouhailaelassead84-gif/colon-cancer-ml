FROM python:3.10

WORKDIR /app

# Copier tout le projet dans le container
COPY . /app

# Installer pip plus stable
RUN pip install --upgrade pip

# Installer les dépendances du dossier train
RUN pip install --default-timeout=100 --no-cache-dir -r train/requirements.txt

# Lancer le training
CMD ["python", "train/train.py"]