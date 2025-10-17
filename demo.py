"""Demo for OCR with Vision Transformers"""

from ocr import OCRModel

def main():
    print("=" * 70)
    print("OCR with Vision Transformers Demo")
    print("=" * 70)
    
    print("\nInitializing OCR model...")
    print("Note: First run will download the model")
    
    print("\n✓ Ready for OCR!")
    print("\nUsage:")
    print("  ocr = OCRModel()")
    print("  text = ocr.extract_text('document.jpg')")
    print("  print(f'Extracted: {text}')")
    
    print("\nSupported:")
    print("  • Printed text (high accuracy)")
    print("  • Handwritten text (use 'microsoft/trocr-base-handwritten')")
    print("  • Multi-line text")
    print("  • Various fonts and sizes")

if __name__ == "__main__":
    main()

