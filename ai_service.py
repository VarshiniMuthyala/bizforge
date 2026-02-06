"""
BizForge AI Services Module
Integration with Groq (LLaMA) and Hugging Face (IBM Granite) for AI generation
"""
import json
import os
import uuid
import base64
from typing import Dict, Any, Optional
from io import BytesIO
from groq import Groq
from huggingface_hub import InferenceClient
from PIL import Image
from .config import settings


class AIService:
    """AI service for brand generation, content creation, and chat"""
    
    def __init__(self):
        self.groq_client = None
        self.hf_client = None
        
        if settings.GROQ_API_KEY:
            self.groq_client = Groq(api_key=settings.GROQ_API_KEY)
        
        if settings.HUGGINGFACE_TOKEN:
            self.hf_client = InferenceClient(token=settings.HUGGINGFACE_TOKEN)
    
    def _extract_json(self, text: str) -> Any:
        try:
            # Try direct parse
            return json.loads(text)
        except json.JSONDecodeError:
            # Try to find JSON in code blocks or between braces
            import re
            json_match = re.search(r'\[.*\]|\{.*\}', text, re.DOTALL)
            if json_match:
                try:
                    return json.loads(json_match.group())
                except:
                    pass
            return None

    async def generate_brand_names(self, industry: str, keywords: str, style: str = "modern") -> Dict[str, Any]:
        """Generate brand names using Groq LLaMA"""
        if not self.groq_client:
            return {"error": "Groq API key not configured"}
        
        prompt = f"""Generate 5 unique, memorable brand names for a {industry} business.
Keywords: {keywords}
Style: {style}

Requirements:
- Creative and memorable
- Easy to pronounce
- Modern and professional

Return ONLY a valid JSON array of objects with 'name' and 'description' keys. No other text."""
        
        try:
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a creative brand naming expert. You always respond with ONLY valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=1000
            )
            
            result = response.choices[0].message.content
            names = self._extract_json(result)
            
            if names:
                return {"names": names, "model": "llama-3.3-70b"}
            else:
                return {"names": [{"name": "Error", "description": "Failed to parse AI response: " + result[:100]}], "model": "llama-3.3-70b"}
        
        except Exception as e:
            return {"error": str(e)}
    
    async def generate_logo_concept(self, brand_name: str, industry: str, style: str) -> Dict[str, Any]:
        """Generate logo concept description and an actual image"""
        if not self.groq_client:
            return {"error": "Groq API key not configured"}
        
        # Step 1: Generate the design concept using Groq
        concept_prompt = f"""Create a professional logo design concept for "{brand_name}", a {industry} brand.
Style preference: {style}

Return ONLY a JSON object with these exact keys:
- concept: String describing the visual idea
- colors: Array of 5 hex color codes (e.g. ["#000000", ...])
- typography: String naming suggested fonts
- symbols: Array of 3-5 symbolic elements to include
- image_prompt: A very detailed, high-quality prompt for an image generation AI to create this logo. Focus on shapes, colors, and layout. Avoid text in the image.

No other text before or after the JSON."""
        
        try:
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a professional logo designer. You always respond with ONLY valid JSON."},
                    {"role": "user", "content": concept_prompt}
                ],
                temperature=0.8,
                max_tokens=1500
            )
            
            result = response.choices[0].message.content
            concept_data = self._extract_json(result)
            
            if not concept_data:
                concept_data = {"concept": result, "image_prompt": f"Logo for {brand_name} {industry} {style} style"}

            # Step 2: Generate actual image using Hugging Face if token is available
            image_url = None
            if self.hf_client:
                try:
                    # Get prompt from concept or fallback
                    gen_prompt = concept_data.get("image_prompt", f"A minimalist high-quality professional logo for {brand_name}, {industry}, {style} style, clean background.")
                    
                    # Call HF for image generation (Flux Schnell is fast and high quality)
                    image = self.hf_client.text_to_image(
                        gen_prompt,
                        model="black-forest-labs/FLUX.1-schnell"
                    )
                    
                    # Ensure directory exists
                    logo_dir = os.path.join("static", "img", "logos")
                    os.makedirs(logo_dir, exist_ok=True)
                    
                    # Save image
                    filename = f"logo_{uuid.uuid4().hex}.png"
                    filepath = os.path.join(logo_dir, filename)
                    image.save(filepath)
                    image_url = f"/static/img/logos/{filename}"
                    
                except Exception as img_err:
                    print(f"Image generation error: {img_err}")
            
            return {
                "concept": concept_data, 
                "image_url": image_url,
                "model": "llama-3.3-70b" + (" + flux-schnell" if image_url else "")
            }
        
        except Exception as e:
            return {"error": str(e)}
    
    async def generate_content(self, content_type: str, brand_name: str, topic: str, tone: str = "professional") -> Dict[str, Any]:
        """Generate marketing content using Groq"""
        if not self.groq_client:
            return {"error": "Groq API key not configured"}
        
        prompts = {
            "tagline": f"Create 3 compelling taglines for {brand_name}. Topic: {topic}. Tone: {tone}",
            "description": f"Write a 100-word product/service description for {brand_name}. Topic: {topic}. Tone: {tone}",
            "social": f"Write 3 social media posts for {brand_name}. Topic: {topic}. Tone: {tone}. Include hashtags.",
            "email": f"Write a marketing email for {brand_name}. Topic: {topic}. Tone: {tone}. Include subject line."
        }
        
        prompt = prompts.get(content_type, prompts["description"])
        
        try:
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are an expert marketing copywriter."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=1000
            )
            
            return {
                "content": response.choices[0].message.content,
                "type": content_type,
                "model": "llama-3.3-70b"
            }
        
        except Exception as e:
            return {"error": str(e)}
    
    async def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """Analyze sentiment using Hugging Face"""
        if not self.hf_client:
            # Fallback to simple keyword-based analysis
            positive_words = ["good", "great", "excellent", "amazing", "wonderful", "fantastic", "love"]
            negative_words = ["bad", "terrible", "awful", "hate", "poor", "disappointing"]
            
            text_lower = text.lower()
            pos_count = sum(1 for word in positive_words if word in text_lower)
            neg_count = sum(1 for word in negative_words if word in text_lower)
            
            if pos_count > neg_count:
                sentiment = "positive"
                score = 0.7
            elif neg_count > pos_count:
                sentiment = "negative"
                score = 0.7
            else:
                sentiment = "neutral"
                score = 0.5
            
            return {
                "sentiment": sentiment,
                "score": score,
                "model": "keyword-based-fallback"
            }
        
        try:
            # Use Hugging Face sentiment analysis
            result = self.hf_client.text_classification(
                text,
                model="distilbert-base-uncased-finetuned-sst-2-english"
            )
            
            return {
                "sentiment": result[0]["label"].lower(),
                "score": result[0]["score"],
                "model": "distilbert-sst2"
            }
        
        except Exception as e:
            return {"error": str(e)}
    
    async def chat(self, message: str, context: Optional[str] = None) -> Dict[str, Any]:
        """AI chat assistant for branding questions"""
        if not self.groq_client:
            return {"error": "Groq API key not configured"}
        
        system_prompt = """You are BizForge AI, an expert branding consultant. Help users with:
- Brand naming and identity
- Logo design concepts
- Marketing strategy
- Content creation
- Brand positioning

Be creative, professional, and actionable."""
        
        messages = [{"role": "system", "content": system_prompt}]
        
        if context:
            messages.append({"role": "assistant", "content": f"Context: {context}"})
        
        messages.append({"role": "user", "content": message})
        
        try:
            response = self.groq_client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                temperature=0.7,
                max_tokens=1500
            )
            
            return {
                "response": response.choices[0].message.content,
                "model": "llama-3.3-70b"
            }
        
        except Exception as e:
            return {"error": str(e)}


# Singleton instance
ai_service = AIService()
