FROM python:3.12-slim
RUN pip install --no-cache-dir "psycopg[binary]==3.3.11" redis==8.2.1
COPY shop.py /shop.py
CMD ["python3", "-u", "/shop.py"]
