FROM python:3.11-slim
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ ./
# create log dir and ensure permissions

RUN mkdir -p /var/log/app && chmod 777 /var/log/app
USER 1000
EXPOSE 5000
CMD ["python", "app.py"]