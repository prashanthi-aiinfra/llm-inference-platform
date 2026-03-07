# LLM Inference Platform

This project demonstrates how to deploy a Large Language Model as an API using FastAPI and HuggingFace Transformers.

## Tech Stack

- Python
- FastAPI
- HuggingFace Transformers
- PyTorch

## Features

- LLM inference API
- Text generation endpoint
- REST API with FastAPI

## Run Locally

pip install -r requirements.txt
uvicorn main:app --reload

## API

POST /generate

Example prompt:
"Explain Kubernetes in simple terms"

## Docker Deployment

Build Docker image:

docker build -t llm-api .

Run container:

docker run -p 8000:8000 llm-api

Open API:

http://localhost:8000/docs
