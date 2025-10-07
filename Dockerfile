# Dockerfile
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1

# Create virtual environment
RUN python -m venv /py
ENV PATH="/py/bin:$PATH"

# Install required system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    build-essential \
    graphviz \
    graphviz-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY ./requirements.txt /requirements.txt
RUN pip install --upgrade pip && pip install -r /requirements.txt

# Copy app code
COPY ./backend /backend
WORKDIR /backend

# Expose port and run
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

