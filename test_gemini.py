"""
Quick test script to verify Gemini Vision API integration.
Run this to test if your API key works before using it in the app.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from services.gemini_service import extract_and_summarize_event_poster

# Load environment variables
load_dotenv()

def test_gemini_api():
    """Test Gemini API with a sample image."""
    
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key == "your-gemini-api-key-here":
        print("❌ ERROR: Gemini API key not configured!")
        print("Please add your API key to the .env file:")
        print("GEMINI_API_KEY=your-actual-api-key-here")
        return
    
    print("✅ API key found!")
    print(f"Key preview: {api_key[:10]}...{api_key[-5:]}")
    print("\n" + "="*60)
    print("Testing Gemini Vision API...")
    print("="*60 + "\n")
    
    # You can test with any image file
    test_image_path = input("Enter path to test image (or press Enter to skip): ").strip()
    
    if not test_image_path:
        print("\n⚠️  No image provided. Skipping actual API test.")
        print("To test with an image:")
        print("1. Save an event poster as 'test_poster.jpg'")
        print("2. Run: python test_gemini.py")
        print("3. Enter the image path when prompted")
        return
    
    test_path = Path(test_image_path)
    
    if not test_path.exists():
        print(f"❌ ERROR: Image not found at {test_path}")
        return
    
    print(f"📸 Processing image: {test_path.name}")
    print("⏳ Please wait... (this may take 5-10 seconds)\n")
    
    try:
        result = extract_and_summarize_event_poster(test_path, api_key)
        
        if result.get("success"):
            print("✅ SUCCESS! Gemini API is working!\n")
            print("="*60)
            print("EXTRACTED TEXT:")
            print("="*60)
            print(result.get("extracted_text", "N/A")[:500])
            if len(result.get("extracted_text", "")) > 500:
                print("... (truncated)")
            
            print("\n" + "="*60)
            print("SUMMARY POINTS:")
            print("="*60)
            for i, point in enumerate(result.get("summary_points", []), 1):
                print(f"{i}. {point}")
            
            print("\n" + "="*60)
            print("KEY TOPICS:")
            print("="*60)
            topics = result.get("key_topics", [])
            if topics:
                print(", ".join(topics))
            else:
                print("No topics extracted")
            
            print("\n✅ Your Gemini integration is ready to use!")
            
        else:
            print("❌ API call failed!")
            print(f"Error: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Check your internet connection")
        print("2. Verify your API key is correct")
        print("3. Make sure you have API quota remaining")
        print("4. Check if the image file is valid (PNG/JPG)")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("GEMINI VISION API TEST")
    print("="*60 + "\n")
    test_gemini_api()
    print("\n" + "="*60)
    print("Test complete!")
    print("="*60 + "\n")
