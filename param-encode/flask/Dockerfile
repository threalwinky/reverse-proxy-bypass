FROM python:3.11

WORKDIR /flask

COPY . .
RUN pip install --no-cache-dir -r requirements.txt

CMD ["python3", "main.py"]