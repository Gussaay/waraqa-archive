FROM python:3.12-slim
RUN pip install --no-cache-dir waraqa
WORKDIR /app
COPY watcher.py .
CMD ["python", "watcher.py"]
