import re

def clean_text(text):
    """
    Cleans the input text by:
    1. Converting to lowercase
    2. Removing special characters and numbers
    3. Removing extra spaces
    """
    if not isinstance(text, str):
        return ""
    
    # Convert text to lowercase
    text = text.lower()
    
    # Remove special characters and numbers (keep only alphabets and spaces)
    text = re.sub(r'[^a-z\s]', '', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
