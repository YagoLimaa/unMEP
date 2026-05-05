FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir pandas numpy

COPY main.py data.json ./

CMD ["python", "main.py"]
