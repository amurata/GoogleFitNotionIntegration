FROM python:3.13-slim

WORKDIR /app

# 依存関係をコピーしてインストール
COPY requirements.txt .
COPY src/requirements.txt src/
RUN pip install --no-cache-dir -r requirements.txt

# アプリケーションコードをコピー
COPY . .

# 環境変数を設定
ENV PORT=8080

# main.py は src を起点にローカルモジュールをインポートする
WORKDIR /app/src
CMD exec gunicorn --workers 1 --threads 8 --timeout 0 --bind ":$PORT" 'functions_framework:create_app("http_handler")'
