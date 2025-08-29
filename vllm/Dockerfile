# Placeholder Dockerfile to wrap upstream vLLM with your config entrypoint
FROM python:3.11-slim
RUN pip install vllm==0.5.0
EXPOSE 8000
CMD ["python","-m","vllm.entrypoints.openai.api_server","--port","8000"]
