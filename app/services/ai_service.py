import google.generativeai as genai
import logging
import base64
from typing import Optional

logger = logging.getLogger(__name__)

class AIService:
    """
    Core AI middleware service layer managing integration with Google Gemini API 
    for text generation, translation routing, and multimodal image analysis.
    """
    
    def __init__(self, default_model: str = "gemini-2.5-flash"):
        """
        Initializes the AI pipeline with a specified deployment model.
        """
        self.default_model = default_model

    async def generate_chat_response(self, message: str, language: str, api_key: str) -> str:
        """
        Generates a contextual chat response using the Gemini API infrastructure with explicit multilingual formatting.
        
        Args:
            message (str): The text message input received from the user.
            language (str): Destination ISO-639-1 language code string for translation output.
            api_key (str): Secret authentication token targeting the Google Generative AI servers.
            
        Returns:
            str: Generated context text response or structured fallback message.
        """
        if not api_key:
            logger.warning("Missing API token configuration context. Executing default safety fallback route.")
            return f"Fallback response: I am unable to connect to the AI service right now. Please try again later. (Language: {language})"
            
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(self.default_model)
            
            system_prompt = (
                f"You are a helpful assistant for the FIFA World Cup 2026. "
                f"Respond to all user queries in the language code '{language}'. "
                f"Provide concise, accurate, and safe answers."
            )
            full_prompt = f"{system_prompt}\n\nUser: {message}"
            
            response = await model.generate_content_async(full_prompt)
            if response and response.text:
                return response.text
            return "Sorry, I could not generate a response string from the upstream LLM handler."
            
        except Exception as e:
            logger.error(f"Gemini API endpoint failure inside chat pipeline: {str(e)}")
            return "An error occurred while communicating with the AI service. Please verify your API key or try again later."

    async def analyze_image(self, base64_data: str, api_key: str) -> str:
        """
        Processes encoded base64 visual payloads utilizing Multimodal Computer Vision capabilities.
        
        Args:
            base64_data (str): Inbound continuous base64 string data of the targeting binary image file.
            api_key (str): Secret authentication token targeting the Google Generative AI servers.
            
        Returns:
            str: Structured text extraction, layout assessment, or safety summary description.
        """
        if not api_key:
            logger.warning("Missing API token context during visual scanning execution. Diverting to default safety handler.")
            return "Fallback response: The image analyzer is currently offline. Ensure API keys are configured."
            
        try:
            # Clean up potential data URI prefix splits inside frontend canvas streams
            if "base64," in base64_data:
                base64_data = base64_data.split("base64,")[1]
                
            image_bytes = base64.b64decode(base64_data)
            
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(self.default_model)
            
            prompt = (
                "Analyze this image in the context of the FIFA World Cup 2026. "
                "If it's a ticket, extract the seat, gate, and match details. "
                "If it's a signboard, translate or explain the directions. "
                "Provide a concise summary."
            )
            
            response = await model.generate_content_async(
                contents=[
                    {'mime_type': 'image/jpeg', 'data': image_bytes},
                    prompt
                ]
            )
            
            if response and response.text:
                return response.text
            return "Could not analyze the provided image payload context safely."
            
        except Exception as e:
            logger.error(f"Gemini API endpoint failure inside vision validation context: {str(e)}")
            return "Failed to process the image. Please make sure it's a valid image format."

# Instantiating singleton wrapper service to preserve architectural calls in main.py
ai_service = AIService()

