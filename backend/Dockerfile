FROM python:3.11-slim

WORKDIR /app

# system deps for many libs (build tools)
RUN apt-get update && apt-get install -y build-essential gcc && rm -rf /var/lib/apt/lists/*

# copy and install python requirements
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# copy application code
COPY . /app

# point Google credentials env var (Docker Compose montará o JSON como volume)
ENV GOOGLE_APPLICATION_CREDENTIALS=/app/vision-credentials.json

EXPOSE 8000

# default command for dev (overridden in docker-compose for backend)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
