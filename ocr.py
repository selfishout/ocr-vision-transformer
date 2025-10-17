"""
OCR with Vision Transformers
"""

import torch
from transformers import TrOCRProcessor, VisionEncoderDecoderModel
from PIL import Image


class OCRModel:
    """OCR using TrOCR."""
    
    def __init__(self, model='microsoft/trocr-base-printed', device=None):
        """Initialize OCR model."""
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        
        print(f"Loading TrOCR model...")
        self.processor = TrOCRProcessor.from_pretrained(model)
        self.model = VisionEncoderDecoderModel.from_pretrained(model)
        self.model.to(self.device)
        self.model.eval()
        
        print(f"OCR model loaded on {self.device}")
    
    def extract_text(self, image_path):
        """Extract text from image."""
        # Load image
        image = Image.open(image_path).convert('RGB')
        
        # Process image
        pixel_values = self.processor(image, return_tensors="pt").pixel_values
        pixel_values = pixel_values.to(self.device)
        
        # Generate text
        with torch.no_grad():
            generated_ids = self.model.generate(pixel_values)
        
        text = self.processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
        
        return text
    
    def extract_text_batch(self, image_paths):
        """Extract text from multiple images."""
        texts = []
        for path in image_paths:
            text = self.extract_text(path)
            texts.append(text)
        return texts


if __name__ == "__main__":
    print("OCR with Vision Transformers Module")
    print("Usage: ocr = OCRModel()")
    print("       text = ocr.extract_text('document.jpg')")

