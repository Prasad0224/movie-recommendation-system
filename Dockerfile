FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose ports
EXPOSE 8000 8501

# Run FastAPI + Streamlit
CMD sh -c "uvicorn main:app --host 0.0.0.0 --port 8000 & streamlit run app.py --server.address=0.0.0.0 --server.port=8501"