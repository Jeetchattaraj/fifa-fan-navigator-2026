from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import logging
from .config import get_settings, Settings
from .services import ai_service, router

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="FIFA 2026 Smart Fan Navigator & Multimodal Assistant",
    description="API for routing and multilingual AI assistance",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000, description="The user's message")
    language: str = Field(default="en", max_length=10, description="Target language code")

class ChatResponse(BaseModel):
    response: str
    language: str

class RouteRequest(BaseModel):
    start_location: str = Field(..., min_length=1, max_length=100)
    end_location: str = Field(..., min_length=1, max_length=100)
    accessibility_needs: bool = Field(default=False)

class RouteResponse(BaseModel):
    path: list[str]
    estimated_time_mins: int
    accessibility_friendly: bool
    description: str

class ImageAnalysisRequest(BaseModel):
    base64_image: str = Field(..., description="Base64 encoded image data")

class ImageAnalysisResponse(BaseModel):
    analysis: str

@app.get("/")
async def root():
    return {"message": "Welcome to FIFA 2026 Smart Fan Navigator API"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest, settings: Settings = Depends(get_settings)):
    try:
        response = await ai_service.generate_chat_response(
            message=request.message,
            language=request.language,
            api_key=settings.gemini_api_key
        )
        return ChatResponse(response=response, language=request.language)
    except Exception as e:
        logger.error(f"Chat error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during chat processing")

@app.post("/api/route", response_model=RouteResponse)
async def route_endpoint(request: RouteRequest):
    try:
        route_info = await router.calculate_route(
            start=request.start_location,
            end=request.end_location,
            accessibility=request.accessibility_needs
        )
        return RouteResponse(**route_info)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.error(f"Routing error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during route calculation")

@app.post("/api/vision", response_model=ImageAnalysisResponse)
async def vision_endpoint(request: ImageAnalysisRequest, settings: Settings = Depends(get_settings)):
    try:
        analysis = await ai_service.analyze_image(
            base64_data=request.base64_image,
            api_key=settings.gemini_api_key
        )
        return ImageAnalysisResponse(analysis=analysis)
    except Exception as e:
        logger.error(f"Vision error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during image analysis")
