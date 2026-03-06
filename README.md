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
