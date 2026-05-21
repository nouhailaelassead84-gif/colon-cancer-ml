FROM python:3.10

WORKDIR /app

# Copier tout le projet
COPY . /app

# Upgrade pip (important pour stabilité)
RUN pip install --upgrade pip

# Installer les dépendances du deploy
RUN pip install --default-timeout=100 --no-cache-dir -r deploy/requirements.txt

# Lancer l'application Flask
CMD ["python", "deploy/app.py"]