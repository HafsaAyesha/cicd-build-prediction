
# Use Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy trained model and inference script
COPY model.pkl .
COPY inference.py .

# Run inference application
CMD ["python", "inference.py"]
