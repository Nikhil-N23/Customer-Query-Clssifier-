import google.generativeai as genai
import os
import sys

# Configure Gemini API
genai.configure(api_key="AIzaSyCLi-lpAXuw1nPuUi4ZIBL5UbQhwGNPWcA")

def predict_category(query):
    # Determine the category using Gemini
    model = genai.GenerativeModel('gemini-2.5-flash')
    prompt = f"""Classify the following customer query into exactly one of these four categories: Billing, Technical, Sales, General.
Return ONLY the category name without any extra text or punctuation.

Query: {query}
Category:"""
    response = model.generate_content(prompt)
    return response.text.strip()

if __name__ == "__main__":
    print("-" * 40)
    print("Customer Query Classifier (Gemini Powered)")
    print("-" * 40)
    
    while True:
        user_query = input("\nEnter your query (or type 'quit' to exit): ")
        if user_query.lower() in ['quit', 'exit', 'q']:
            break
            
        try:
            category = predict_category(user_query)
            print(f"Predicted Category: {category}")
        except Exception as e:
            print(f"Error: {e}")
