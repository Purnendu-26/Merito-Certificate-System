"""
Quick script to list available Gemini models for your API key.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key or api_key == "your-gemini-api-key-here":
    print("❌ ERROR: Gemini API key not configured!")
    print("Please add your API key to the .env file")
    exit(1)

print("✅ API key found!")
print("\nFetching available models...\n")

try:
    genai.configure(api_key=api_key)
    
    print("="*60)
    print("AVAILABLE GEMINI MODELS:")
    print("="*60)
    
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"\n✅ {model.name}")
            print(f"   Display Name: {model.display_name}")
            print(f"   Description: {model.description}")
            print(f"   Methods: {', '.join(model.supported_generation_methods)}")
    
    print("\n" + "="*60)
    print("\nUse one of these model names in gemini_service.py")
    print("="*60)
    
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    print("\nMake sure:")
    print("1. API key is correct")
    print("2. Generative Language API is enabled")
    print("3. You have internet connection")
