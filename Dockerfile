FROM python:3.14-slim
WORKDIR /docker

COPY requirements.txt ./
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY ./ ./

CMD ["python3", "-m", "flask", "--app", "loan", "run", "--host", "0.0.0.0"]
