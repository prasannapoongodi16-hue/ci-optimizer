FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install fastapi uvicorn pydantic streamlit requests

CMD ["uvicorn", "api.server:app", "--host", "0.0.0.0", "--port", "8000"]