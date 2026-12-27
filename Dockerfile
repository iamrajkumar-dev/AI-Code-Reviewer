# 1. Python irukura oru chinna Linux box edukrom
FROM python:3.11-slim

# 2. Box kulla /app nu oru folder create panrom
WORKDIR /app

# 3. Namma files-a box kulla copy panrom
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# 4. Server-a port 8000-la start panrom
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
