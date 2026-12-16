FROM python:3.14-slim-bookworm
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd --create-home --uid 10001 app
COPY app.py test_app.py ./
COPY scripts/check.sh scripts/check.sh
USER app
ENV PORT=3000
EXPOSE 3000
CMD ["sh", "-c", "exec gunicorn --bind 0.0.0.0:$PORT --access-logfile - --error-logfile - app:app"]