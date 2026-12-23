FROM python:3.12-slim

ARG APP_VERSION=dev
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000 \
    APP_VERSION=${APP_VERSION}

WORKDIR /app
COPY server.py /app/server.py

# Run as an unprivileged user rather than root.
RUN useradd --system --uid 10001 --no-create-home appuser
USER 10001

EXPOSE 8000
CMD ["python", "server.py"]
