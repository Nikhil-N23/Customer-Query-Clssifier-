import sys
import os
import warnings

# Suppress google.api_core FutureWarning
warnings.filterwarnings('ignore')

# Adjust path to enable importing from src.predict
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.predict import predict_category

print("--- AI PREDICTION STARTED ---")
query = "I want a refund for my last invoice"
print(f"Query: {query}")
try:
    result = predict_category(query)
    print(f"Result: {result}")
except Exception as e:
    print(f"API Error Occurred: {repr(e)}")
print("-----------------------------")
