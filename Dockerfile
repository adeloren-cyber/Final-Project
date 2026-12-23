FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
WORKDIR /app/finale
CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]