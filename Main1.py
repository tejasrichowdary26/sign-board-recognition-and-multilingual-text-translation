import easyocr
from googletrans import Translator

def recognize_and_translate():
    image_path = "sign.jpg"

    # Load EasyOCR reader (English)
    reader = easyocr.Reader(['en'])

    # Read text
    result = reader.readtext(image_path, detail=0)

    detected_text = " ".join(result)

    print("\nDetected Text:")
    print(detected_text)

    # Translate
    target_language = input("\nEnter language code (en, hi, fr, es, de): ")

    translator = Translator()
    translated = translator.translate(detected_text, dest=target_language)

    print("\nTranslated Text:")
    print(translated.text)

if __name__ == "__main__":
    recognize_and_translate()