# Use the official slim version of Python 3.12 as the base image
FROM python:3.12-slim

# Install required system packages:
# - libgl1-mesa-glx: provides OpenGL support for rendering
# - libglib2.0-0: core library for system integration
# - poppler-utils: tools for PDF processing (e.g., pdftotext)
# - tesseract-ocr: open-source OCR engine for extracting text from images
# Then clean the package manager cache to reduce image size
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    poppler-utils \
    tesseract-ocr \
    && apt-get clean

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install Python dependencies listed in the requirements file
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 5000 (commonly used for Flask apps
EXPOSE 5000

# Define the default command to run the application
CMD ["python", "main.py"]



