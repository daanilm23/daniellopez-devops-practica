FROM python:3.12-slim

WORKDIR /app

# Copiamos solo requirements primero para aprovechar la cache
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el resto del código
COPY . .

# Ejecutar la práctica
CMD ["python", "Tiendas_online/main.py"]
