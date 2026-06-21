"""
Language Detection Module
Detects whether user input is in Sinhala, Tamil, or English
"""

from langdetect import detect, LangDetectException

def detect_language(text):
    """
    Detect language of the input text
    Returns: 'si' for Sinhala, 'ta' for Tamil, 'en' for English, 'unknown' for others
    """
    try:
        lang = detect(text)
        
        # Map langdetect codes to our codes
        if lang == 'si':
            return 'si'
        elif lang == 'ta':
            return 'ta'
        elif lang == 'en':
            return 'en'
        else:
            return 'unknown'
    except LangDetectException:
        return 'unknown'

def get_language_name(lang_code):
    """Get full language name from code"""
    languages = {
        'si': 'සිංහල (Sinhala)',
        'ta': 'தமிழ் (Tamil)',
        'en': 'English',
        'unknown': 'Unknown'
    }
    return languages.get(lang_code, 'Unknown')

# Test function
if __name__ == "__main__":
    test_texts = [
        "ශ්‍රී ලංකාව ගැන කියන්න",
        "இலங்கை பற்றி சொல்லுங்கள்",
        "Tell me about Sri Lanka",
        "මේක test එකක්"
    ]
    
    for text in test_texts:
        lang = detect_language(text)
        print(f"Text: {text}")
        print(f"Detected: {get_language_name(lang)}\n")
