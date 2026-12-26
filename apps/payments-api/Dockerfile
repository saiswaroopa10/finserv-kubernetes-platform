FROM python:3.13-slim

WORKDIR /app

COPY app.py .

RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --system --no-create-home appuser \
    && python -m pip uninstall -y pip

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
