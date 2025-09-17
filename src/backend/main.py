from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import firebase_admin
from firebase_admin import credentials, firestore, auth
from google.cloud import aiplatform
import uvicorn
import os
from datetime import datetime
from pydantic import BaseModel
from typing import Optional, List
import json

# Initialize FastAPI
app = FastAPI(
    title="MindBloom API",
    description="AI-Powered Mental Wellness Platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Initialize Firebase
if not firebase_admin._apps:
    # Use service account key from environment
    cred = credentials.Certificate({
        "type": "service_account",
        "project_id": os.getenv("GOOGLE_CLOUD_PROJECT_ID"),
        "private_key_id": os.getenv("FIREBASE_PRIVATE_KEY_ID"),
        "private_key": os.getenv("FIREBASE_PRIVATE_KEY").replace('\\n', '\n'),
        "client_email": os.getenv("FIREBASE_CLIENT_EMAIL"),
        "client_id": os.getenv("FIREBASE_CLIENT_ID"),
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
    })
    firebase_admin.initialize_app(cred)

db = firestore.client()

# Initialize Vertex AI
aiplatform.init(
    project=os.getenv("GOOGLE_CLOUD_PROJECT_ID"),
    location="us-central1"
)

# Pydantic models
class JournalEntry(BaseModel):
    content: str
    mood_rating: Optional[int] = None
    tags: Optional[List[str]] = []

class MoodEntry(BaseModel):
    mood_value: int  # 1-5 scale
    mood_label: str
    notes: Optional[str] = None

class CheckInData(BaseModel):
    mood_value: int
    wellness_checklist: List[str]
    notes: Optional[str] = None

class ChatMessage(BaseModel):
    message: str
    context: Optional[str] = None

# Authentication dependency
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        # Verify Firebase token
        decoded_token = auth.verify_id_token(credentials.credentials)
        return decoded_token
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "MindBloom API"}

# Authentication endpoints
@app.post("/auth/verify")
async def verify_token(user = Depends(get_current_user)):
    return {"user_id": user["uid"], "email": user.get("email")}

# Journal endpoints
@app.post("/journal/entries")
async def create_journal_entry(
    entry: JournalEntry,
    user = Depends(get_current_user)
):
    try:
        # Analyze mood from text using Vertex AI
        mood_analysis = await analyze_text_mood(entry.content)
        
        # Create journal entry document
        entry_data = {
            "user_id": user["uid"],
            "content": entry.content,
            "mood_rating": entry.mood_rating,
            "ai_mood_analysis": mood_analysis,
            "tags": entry.tags,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        # Save to Firestore
        doc_ref = db.collection("journal_entries").add(entry_data)
        
        return {
            "id": doc_ref[1].id,
            "mood_analysis": mood_analysis,
            "message": "Journal entry created successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/journal/entries")
async def get_journal_entries(
    limit: int = 10,
    user = Depends(get_current_user)
):
    try:
        entries = (
            db.collection("journal_entries")
            .where("user_id", "==", user["uid"])
            .order_by("created_at", direction=firestore.Query.DESCENDING)
            .limit(limit)
            .stream()
        )
        
        result = []
        for entry in entries:
            entry_data = entry.to_dict()
            entry_data["id"] = entry.id
            result.append(entry_data)
        
        return {"entries": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Mood tracking endpoints
@app.post("/mood/entries")
async def create_mood_entry(
    mood: MoodEntry,
    user = Depends(get_current_user)
):
    try:
        mood_data = {
            "user_id": user["uid"],
            "mood_value": mood.mood_value,
            "mood_label": mood.mood_label,
            "notes": mood.notes,
            "created_at": datetime.utcnow()
        }
        
        doc_ref = db.collection("mood_entries").add(mood_data)
        
        return {
            "id": doc_ref[1].id,
            "message": "Mood entry created successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/mood/analytics")
async def get_mood_analytics(
    days: int = 30,
    user = Depends(get_current_user)
):
    try:
        # Get mood entries for analytics
        from datetime import timedelta
        start_date = datetime.utcnow() - timedelta(days=days)
        
        entries = (
            db.collection("mood_entries")
            .where("user_id", "==", user["uid"])
            .where("created_at", ">=", start_date)
            .order_by("created_at")
            .stream()
        )
        
        mood_data = [entry.to_dict() for entry in entries]
        
        # Calculate analytics
        if mood_data:
            avg_mood = sum(entry["mood_value"] for entry in mood_data) / len(mood_data)
            trend = "improving" if len(mood_data) > 1 and mood_data[-1]["mood_value"] > mood_data[0]["mood_value"] else "stable"
        else:
            avg_mood = 0
            trend = "no_data"
        
        return {
            "average_mood": round(avg_mood, 1),
            "trend": trend,
            "total_entries": len(mood_data),
            "mood_data": mood_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Daily check-in endpoints
@app.post("/checkin")
async def daily_checkin(
    checkin: CheckInData,
    user = Depends(get_current_user)
):
    try:
        checkin_data = {
            "user_id": user["uid"],
            "mood_value": checkin.mood_value,
            "wellness_checklist": checkin.wellness_checklist,
            "notes": checkin.notes,
            "date": datetime.utcnow().date().isoformat(),
            "created_at": datetime.utcnow()
        }
        
        # Check if user already checked in today
        today = datetime.utcnow().date().isoformat()
        existing = db.collection("daily_checkins").where("user_id", "==", user["uid"]).where("date", "==", today).get()
        
        if existing:
            # Update existing checkin
            doc_ref = existing[0].reference
            doc_ref.update(checkin_data)
            return {"message": "Daily check-in updated successfully"}
        else:
            # Create new checkin
            doc_ref = db.collection("daily_checkins").add(checkin_data)
            return {"id": doc_ref[1].id, "message": "Daily check-in completed successfully"}
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# AI Chat endpoints
@app.post("/chat/message")
async def chat_with_ai(
    chat: ChatMessage,
    user = Depends(get_current_user)
):
    try:
        # Generate AI response using Vertex AI
        ai_response = await generate_ai_response(chat.message, chat.context, user["uid"])
        
        # Save chat history
        chat_data = {
            "user_id": user["uid"],
            "user_message": chat.message,
            "ai_response": ai_response,
            "context": chat.context,
            "created_at": datetime.utcnow()
        }
        
        db.collection("chat_history").add(chat_data)
        
        return {"response": ai_response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# AI Helper Functions
async def analyze_text_mood(text: str) -> dict:
    """
    Analyze mood from text using Vertex AI
    This would use a pre-trained or fine-tuned model
    """
    try:
        # This is a placeholder - implement with actual Vertex AI model
        # You would use vertex AI's text classification or custom model
        
        # For now, return mock analysis
        return {
            "primary_emotion": "neutral",
            "confidence": 0.75,
            "emotions": {
                "joy": 0.1,
                "sadness": 0.2,
                "anger": 0.1,
                "fear": 0.1,
                "neutral": 0.5
            },
            "sentiment_score": 0.0  # -1 to 1
        }
    except Exception as e:
        print(f"Error in mood analysis: {e}")
        return {"error": "Analysis failed"}

async def generate_ai_response(message: str, context: str, user_id: str) -> str:
    """
    Generate AI response using Vertex AI
    """
    try:
        # This would use Vertex AI's text generation
        # Could be PaLM, Gemini, or fine-tuned model
        
        # Get user context from previous conversations
        user_context = await get_user_context(user_id)
        
        # For now, return contextual response
        responses = [
            "I understand how you're feeling. It's completely normal to have ups and downs. Can you tell me more about what's been on your mind?",
            "Thank you for sharing that with me. It sounds like you're going through something important. How can I support you today?",
            "I hear you. It takes courage to express these feelings. What would help you feel a bit better right now?",
            "That's a lot to process. Remember that it's okay to take things one step at a time. What's one small thing you could do for yourself today?"
        ]
        
        return responses[len(message) % len(responses)]
    except Exception as e:
        return "I'm here to listen and support you. How are you feeling today?"

async def get_user_context(user_id: str) -> dict:
    """Get user's recent activity for context"""
    try:
        # Get recent mood entries, journal entries, etc.
        recent_moods = (
            db.collection("mood_entries")
            .where("user_id", "==", user_id)
            .order_by("created_at", direction=firestore.Query.DESCENDING)
            .limit(5)
            .stream()
        )
        
        return {
            "recent_moods": [mood.to_dict() for mood in recent_moods],
            "user_id": user_id
        }
    except Exception as e:
        return {}

# Analytics endpoints
@app.get("/analytics/dashboard")
async def get_dashboard_analytics(user = Depends(get_current_user)):
    try:
        user_id = user["uid"]
        
        # Get various analytics
        mood_analytics = await get_mood_analytics(30, user)
        
        # Get streak information
        streak = await calculate_user_streak(user_id)
        
        # Get journal count
        journal_count = len(list(db.collection("journal_entries").where("user_id", "==", user_id).stream()))
        
        return {
            "mood_analytics": mood_analytics,
            "streak_days": streak,
            "total_journal_entries": journal_count,
            "user_id": user_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def calculate_user_streak(user_id: str) -> int:
    """Calculate user's daily check-in streak"""
    try:
        # Get all check-ins ordered by date
        checkins = (
            db.collection("daily_checkins")
            .where("user_id", "==", user_id)
            .order_by("date", direction=firestore.Query.DESCENDING)
            .stream()
        )
        
        checkin_dates = [checkin.to_dict()["date"] for checkin in checkins]
        
        if not checkin_dates:
            return 0
        
        # Calculate consecutive days
        from datetime import datetime, timedelta
        current_date = datetime.utcnow().date()
        streak = 0
        
        for i, date_str in enumerate(checkin_dates):
            date = datetime.fromisoformat(date_str).date()
            expected_date = current_date - timedelta(days=i)
            
            if date == expected_date:
                streak += 1
            else:
                break
        
        return streak
    except Exception as e:
        return 0

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)