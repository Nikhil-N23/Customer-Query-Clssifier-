import google.generativeai as genai
import warnings
warnings.filterwarnings('ignore')

genai.configure(api_key="AIzaSyCLi-lpAXuw1nPuUi4ZIBL5UbQhwGNPWcA")

with open("models.txt", "w") as f:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            f.write(m.name + "\n")
