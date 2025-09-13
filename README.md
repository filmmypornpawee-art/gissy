# OCR Web Application

A web application built with FastHTML and Google GenAI for Optical Character Recognition (OCR) from uploaded images and PDF files.

## Features

- Upload and process images (JPG, JPEG, PNG, GIF, BMP)
- Upload and process PDF files
- Extract text using Google GenAI (Gemini 1.5 Flash)
- Clean, responsive web interface
- Docker support

## Requirements

- Python 3.11+
- Google GenAI API key

## Installation

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

### Docker

1. Build the Docker image:
```bash
docker build -t ocr-app .
```

2. Run the container:
```bash
docker run -p 5000:5000 ocr-app
```

## Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Click "Choose File" and select an image or PDF file
3. Click "Extract Text" to process the file
4. View the extracted text on the results page

## API Key

The application uses the provided Google GenAI API key: `AIzaSyCjy59ZV2SluTgrT_X28eLYFlp1ZEd3fvU`

## Supported File Types

- **Images**: JPG, JPEG, PNG, GIF, BMP
- **Documents**: PDF

## Technology Stack

- **Backend**: FastHTML (Python web framework)
- **OCR Engine**: Google GenAI (Gemini 1.5 Flash)
- **Image Processing**: Pillow (PIL)
- **PDF Processing**: PyMuPDF
- **Frontend**: Bootstrap 5
- **Containerization**: Docker with Debian base
