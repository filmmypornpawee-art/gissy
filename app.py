from fasthtml.common import *
from google import genai
import os
import tempfile
import base64
from PIL import Image
import fitz  # PyMuPDF for PDF processing
import io

# Configure Google GenAI
genai.configure(api_key="AIzaSyCjy59ZV2SluTgrT_X28eLYFlp1ZEd3fvU")

# Initialize the model
model = genai.GenerativeModel('gemini-1.5-flash')

# Create FastHTML app
app = FastHTML()

def process_image_for_ocr(image_data):
    """Process image data for OCR using Google GenAI"""
    try:
        # Create a PIL Image from the data
        image = Image.open(io.BytesIO(image_data))
        
        # Convert to RGB if necessary
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Use Google GenAI for OCR
        response = model.generate_content([
            "Extract all text from this image. Return only the extracted text without any additional formatting or explanations.",
            image
        ])
        
        return response.text
    except Exception as e:
        return f"Error processing image: {str(e)}"

def extract_images_from_pdf(pdf_data):
    """Extract images from PDF and return as list of image data"""
    try:
        pdf_document = fitz.open(stream=pdf_data, filetype="pdf")
        images = []
        
        for page_num in range(pdf_document.page_count):
            page = pdf_document[page_num]
            # Convert PDF page to image
            pix = page.get_pixmap()
            img_data = pix.tobytes("png")
            images.append(img_data)
        
        pdf_document.close()
        return images
    except Exception as e:
        raise Exception(f"Error extracting images from PDF: {str(e)}")

@app.route("/")
def index():
    """Main page with file upload form"""
    return Html(
        Head(
            Title("OCR Web Application"),
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Link(rel="stylesheet", href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css")
        ),
        Body(
            Div(
                Div(
                    H1("OCR Web Application", class_="text-center mb-4"),
                    P("Upload an image or PDF file to extract text using Google GenAI", class_="text-center text-muted mb-4"),
                    class_="container"
                ),
                Div(
                    Form(
                        Div(
                            Label("Choose File", for_="file", class_="form-label"),
                            Input(type="file", id="file", name="file", class="form-control", accept=".jpg,.jpeg,.png,.gif,.bmp,.pdf", required=True),
                            class_="mb-3"
                        ),
                        Button("Extract Text", type="submit", class_="btn btn-primary"),
                        method="post",
                        enctype="multipart/form-data",
                        action="/upload"
                    ),
                    class_="container"
                ),
                Div(
                    Div(id="result", class="mt-4"),
                    class_="container"
                ),
                class_="py-5"
            ),
            Script(src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js")
        )
    )

@app.route("/upload", methods=["POST"])
def upload_file():
    """Handle file upload and OCR processing"""
    try:
        # Get uploaded file
        file = request.files.get("file")
        if not file:
            return Html(
                Div(
                    Div(
                        H2("Error", class_="text-danger"),
                        P("No file uploaded"),
                        A("Back to Upload", href="/", class_="btn btn-secondary"),
                        class_="container"
                    ),
                    class_="py-5"
                )
            )
        
        file_data = file.read()
        file_extension = file.filename.lower().split('.')[-1] if '.' in file.filename else ''
        
        extracted_text = ""
        
        if file_extension in ['jpg', 'jpeg', 'png', 'gif', 'bmp']:
            # Process image file
            extracted_text = process_image_for_ocr(file_data)
            
        elif file_extension == 'pdf':
            # Process PDF file
            try:
                images = extract_images_from_pdf(file_data)
                all_text = []
                
                for i, img_data in enumerate(images):
                    page_text = process_image_for_ocr(img_data)
                    if page_text.strip():
                        all_text.append(f"Page {i+1}:\n{page_text}")
                
                extracted_text = "\n\n".join(all_text) if all_text else "No text found in PDF"
                
            except Exception as e:
                extracted_text = f"Error processing PDF: {str(e)}"
        else:
            return Html(
                Div(
                    Div(
                        H2("Error", class_="text-danger"),
                        P("Unsupported file type. Please upload an image (jpg, jpeg, png, gif, bmp) or PDF file."),
                        A("Back to Upload", href="/", class_="btn btn-secondary"),
                        class_="container"
                    ),
                    class_="py-5"
                )
            )
        
        # Display results
        return Html(
            Div(
                Div(
                    H2("OCR Results", class_="text-success mb-4"),
                    Div(
                        H4("Extracted Text:", class_="mb-3"),
                        Div(
                            extracted_text if extracted_text else "No text found",
                            class_="bg-light p-3 rounded border",
                            style="white-space: pre-wrap; font-family: monospace;"
                        ),
                        class_="mb-4"
                    ),
                    A("Upload Another File", href="/", class_="btn btn-primary"),
                    class_="container"
                ),
                class_="py-5"
            )
        )
        
    except Exception as e:
        return Html(
            Div(
                Div(
                    H2("Error", class_="text-danger"),
                    P(f"An error occurred: {str(e)}"),
                    A("Back to Upload", href="/", class_="btn btn-secondary"),
                    class_="container"
                ),
                class_="py-5"
            )
        )

if __name__ == "__main__":
    # Run on port 5000 as specified in the FastHTML documentation
    serve(port=5000)
