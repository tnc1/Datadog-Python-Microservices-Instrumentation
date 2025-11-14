FROM python:3.9-slim
WORKDIR /app
RUN apt-get update && apt-get install -y nano \
	&& rm -rf /var/lib/apt/lists/*
RUN pip install Flask ddtrace requests