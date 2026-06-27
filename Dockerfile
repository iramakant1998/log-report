FROM python:3.11-slim

WORKDIR /app

COPY environment/access.log /app/access.log
COPY instruction.md /app/

COPY tests /tests

RUN pip install pytest