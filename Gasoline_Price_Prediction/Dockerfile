#Use an official Python image
FROM python:3.11-slim

#Set the working directory inside the container
WORKDIR /app

#Prevent Python from creating unnecessary files
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

#Copy requirements first to improve Docker build caching
COPY requirements.txt .

#Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

#Copy the Streamlit application into the container
COPY . .

#Expose the default Streamlit port
EXPOSE 8501

#Start the Streamlit application
CMD ["sh", "-c", "streamlit run Home.py --server.address=0.0.0.0 --server.port=${PORT:-8501} --server.headless=true"]