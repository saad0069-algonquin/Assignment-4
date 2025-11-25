FROM python:3.10

ADD app.py .

CMD ["python", "./app.py"]