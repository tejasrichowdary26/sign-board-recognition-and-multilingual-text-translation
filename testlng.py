# from googletrans import Translator

# # Create an instance of the Translator class
# translator = Translator()

# # Translate a single sentence to English (default destination)
# translation = translator.translate('안녕하세요.')
# print(f"Source: {translation.src}, Destination: {translation.dest}, Text: {translation.text}")

# # Translate a single sentence to Japanese
# translation_ja = translator.translate('안녕하세요.', dest='ja')
# print(f"Source: {translation_ja.src}, Destination: {translation_ja.dest}, Text: {translation_ja.text}")

# # Translate with a specified source language
# translation_la = translator.translate('veritas lux mea', src='la', dest='en')
# print(f"Source: {translation_la.src}, Destination: {translation_la.dest}, Text: {translation_la.text}")


# from googletrans import Translator

# translator = Translator()

# detection = translator.detect('이 문장은 한글로 쓰여졌습니다.')
# print(f"Language: {detection.lang}, Confidence: {detection.confidence}")


from googletrans import Translator


translator = Translator(service_urls=['translate.google.com'])
text = input("Enter a word: ")
translation = translator.translate(text, dest='fr')
print("Translation:", translation.text)