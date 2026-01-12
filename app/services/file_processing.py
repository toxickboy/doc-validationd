import base64
import fitz  # PyMuPDF
from fastapi import UploadFile
from PIL import Image
import io

async def process_upload(file: UploadFile) -> list[str]:
    """
    Reads an uploaded file (PDF or Image) and returns a list of base64 encoded image strings.
    """
    contents = await file.read()
    file_extension = file.filename.split(".")[-1].lower()
    base64_images = []

    if file_extension == "pdf":
        # Open PDF with PyMuPDF
        doc = fitz.open(stream=contents, filetype="pdf")
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            # Render page to an image (pixmap)
            pix = page.get_pixmap()
            # Convert to bytes
            img_bytes = pix.tobytes("png")
            # Encode to base64
            base64_str = base64.b64encode(img_bytes).decode("utf-8")
            base64_images.append(f"data:image/png;base64,{base64_str}")
        doc.close()
    
    elif file_extension in ["jpg", "jpeg", "png", "webp"]:
        # It's already an image
        base64_str = base64.b64encode(contents).decode("utf-8")
        mime_type = f"image/{file_extension}"
        if file_extension == "jpg": mime_type = "image/jpeg"
        base64_images.append(f"data:{mime_type};base64,{base64_str}")
    
    else:
        # For unsupported types, we might want to raise an error or just skip
        # For now, let's assume valid input or generic handling
        pass

    return base64_images
