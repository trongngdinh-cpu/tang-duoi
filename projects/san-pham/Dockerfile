FROM python:3.14-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/goi -r requirements.txt

FROM python:3.14-slim
RUN useradd --create-home chay
COPY --from=build /goi /usr/local
WORKDIR /app
COPY src/ src/
ENV PYTHONPATH=/app/src PYTHONUNBUFFERED=1
USER chay
CMD ["uvicorn", "san_pham.web:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log", "--timeout-graceful-shutdown", "20"]
