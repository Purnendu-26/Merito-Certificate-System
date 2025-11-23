"""
Gemini Vision API service for extracting and summarizing event poster content.
Supports Hindi and English text extraction.
"""

import base64
from pathlib import Path
from typing import Dict, List, Optional

import google.generativeai as genai


def configure_gemini(api_key: str):
    """Configure Gemini API with the provided key."""
    if not api_key:
        raise ValueError("Gemini API key is required")
    genai.configure(api_key=api_key)


def encode_image(image_path: Path) -> str:
    """Encode image to base64 string."""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def extract_and_summarize_event_poster(
    image_path: Path, api_key: str
) -> Dict[str, any]:
    """
    Extract text from event poster (Hindi/English) and generate student-friendly summary.
    
    Args:
        image_path: Path to the event poster image
        api_key: Gemini API key
        
    Returns:
        Dictionary containing:
        - success: bool
        - extracted_text: str (raw OCR text)
        - summary_points: List[str] (bullet points)
        - key_topics: List[str] (main topics/skills)
        - error: str (if failed)
    """
    try:
        configure_gemini(api_key)
        
        # Load the image
        with open(image_path, "rb") as f:
            image_data = f.read()
        
        # Create the model - using Gemini 2.5 Flash (fast, stable, multimodal)
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        
        # Craft the prompt for Gemini
        prompt = """
You are analyzing an event poster/notice that may contain text in Hindi, English, or both languages.

Your task:
1. Extract ALL text from this image (including Hindi and English)
2. Understand what this event/session is about
3. Create a student-friendly summary that highlights:
   - What the session covers
   - What skills or knowledge students will learn
   - Key benefits and outcomes
   - Any important topics or learning areas

IMPORTANT RULES:
- Write the summary in clear, simple English only (even if the poster is in Hindi)
- Be positive and encouraging - focus on benefits and opportunities
- Use short bullet points (3-7 points maximum)
- Each point should be one clear sentence
- Focus on what students will GAIN, not warnings or requirements
- Make it exciting and motivating for students

Return your response in this EXACT JSON format:
{
  "extracted_text": "full raw text from the image",
  "summary_points": [
    "First key benefit or learning outcome",
    "Second key benefit or learning outcome",
    "Third key benefit or learning outcome"
  ],
  "key_topics": [
    "Topic 1",
    "Topic 2",
    "Topic 3"
  ]
}

If you cannot read the image or extract text, return:
{
  "extracted_text": "",
  "summary_points": ["Event details will be shared soon"],
  "key_topics": []
}
"""
        
        # Generate content with image
        response = model.generate_content([prompt, {"mime_type": "image/jpeg", "data": image_data}])
        
        # Parse the response
        response_text = response.text.strip()
        
        # Try to extract JSON from the response
        import json
        import re
        
        # Find JSON in the response (it might be wrapped in markdown code blocks)
        json_match = re.search(r'\{[\s\S]*\}', response_text)
        if json_match:
            result = json.loads(json_match.group())
            return {
                "success": True,
                "extracted_text": result.get("extracted_text", ""),
                "summary_points": result.get("summary_points", []),
                "key_topics": result.get("key_topics", []),
            }
        else:
            # Fallback if JSON parsing fails
            return {
                "success": False,
                "error": "Could not parse Gemini response",
                "extracted_text": response_text,
                "summary_points": ["Event details will be shared soon"],
                "key_topics": [],
            }
            
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "extracted_text": "",
            "summary_points": ["Unable to process event poster at this time"],
            "key_topics": [],
        }


def format_summary_html(summary_points: List[str]) -> str:
    """Convert summary points to HTML bullet list."""
    if not summary_points:
        return "<p class='text-text-secondary'>Summary not available</p>"
    
    html = "<ul class='space-y-2'>"
    for point in summary_points:
        html += f"<li class='flex items-start'><i class='fas fa-check-circle text-brand-purple mt-1 mr-2'></i><span>{point}</span></li>"
    html += "</ul>"
    return html
