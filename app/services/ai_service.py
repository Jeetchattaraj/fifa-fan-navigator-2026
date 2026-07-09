import google.generativeai as genai
import logging
import base64
import re
from typing import Optional

logger = logging.getLogger(__name__)

async def generate_chat_response(message: str, language: str, api_key: str) -> str:
    """
    Generates a chat response using Gemini API with multilingual support.
    
    Args:
        message (str): The user's input message.
        language (str): Target language for the response (e.g., 'es', 'fr', 'en').
        api_key (str): Gemini API Key.
        
    Returns:
        str: The AI's response in the requested language.
    """
    if not api_key:
        logger.warning("No API key provided, using fallback response.")
        return f"Fallback response: I am unable to connect to the AI service right now. Please try again later. (Language: {language})"
        
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        system_prompt = f"You are a helpful assistant for the FIFA World Cup 2026. Respond to all user queries in the language code '{language}'. Provide concise, accurate, and safe answers."
        
        full_prompt = f"{system_prompt}\n\nUser: {message}"
        
        response = await model.generate_content_async(full_prompt)
        if response and response.text:
            return response.text
        return "Sorry, I could not generate a response."
    except Exception as e:
        logger.error(f"Gemini API error in chat: {e}")
        return "An error occurred while communicating with the AI service. Please verify your API key or try again later."

async def analyze_image(base64_data: str, api_key: str) -> str:
    """
    Analyzes an image (e.g., ticket, signboard) using Multimodal GenAI.
    
    Args:
        base64_data (str): Base64 encoded image string (may include data URI prefix).
        api_key (str): Gemini API Key.
        
    Returns:
        str: Analysis result.
    """
    if not api_key:
        logger.warning("No API key provided for vision, using fallback.")
        return "Fallback response: The image analyzer is currently offline. Ensure API keys are configured."
        
    try:
        # Clean up data URI prefix if present
        if "base64," in base64_data:
            base64_data = base64_data.split("base64,")[1]
            
        image_bytes = base64.b64decode(base64_data)
        
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = "Analyze this image in the context of the FIFA World Cup 2026. If it's a ticket, extract the seat, gate, and match details. If it's a signboard, translate or explain the directions. Provide a concise summary."
        
        response = await model.generate_content_async(
            contents=[
                {'mime_type': 'image/jpeg', 'data': image_bytes},
                prompt
            ]
        )
        
        if response and response.text:
            return response.text
        return "Could not analyze the image."
    except Exception as e:
        logger.error(f"Gemini API error in vision: {e}")
        return "Failed to process the image. Please make sure it's a valid image format."
