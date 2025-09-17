"""
AI Models for MindBloom - Vertex AI Integration
"""

import os
from google.cloud import aiplatform
from google.cloud.aiplatform.gapic.schema import predict
from typing import Dict, List, Any
import json
import asyncio
from datetime import datetime

class MoodAnalyzer:
    """Mood analysis using Vertex AI"""
    
    def __init__(self):
        self.project_id = os.getenv("GOOGLE_CLOUD_PROJECT_ID")
        self.location = "us-central1"
        self.model_name = "text-emotion-classifier"
        
        # Initialize Vertex AI
        aiplatform.init(project=self.project_id, location=self.location)
    
    async def analyze_mood(self, text: str) -> Dict[str, Any]:
        """
        Analyze mood from text using Vertex AI text classification
        """
        try:
            # For production, you would use a deployed model endpoint
            # This is a placeholder for the actual implementation
            
            # Mock emotion analysis for demonstration
            emotions = self._mock_emotion_analysis(text)
            
            return {
                "primary_emotion": emotions["primary"],
                "confidence": emotions["confidence"],
                "emotions": emotions["scores"],
                "sentiment_score": emotions["sentiment"],
                "analysis_timestamp": datetime.utcnow().isoformat()
            }
        except Exception as e:
            print(f"Error in mood analysis: {e}")
            return self._fallback_analysis()
    
    def _mock_emotion_analysis(self, text: str) -> Dict[str, Any]:
        """Mock emotion analysis - replace with actual Vertex AI model"""
        
        # Simple keyword-based analysis for demonstration
        text_lower = text.lower()
        
        emotion_scores = {
            "joy": 0.0,
            "sadness": 0.0,
            "anger": 0.0,
            "fear": 0.0,
            "surprise": 0.0,
            "neutral": 0.5
        }
        
        # Joy indicators
        joy_words = ["happy", "excited", "great", "wonderful", "amazing", "love", "joy", "grateful"]
        emotion_scores["joy"] = sum(1 for word in joy_words if word in text_lower) * 0.2
        
        # Sadness indicators
        sad_words = ["sad", "depressed", "down", "upset", "cry", "lonely", "hurt"]
        emotion_scores["sadness"] = sum(1 for word in sad_words if word in text_lower) * 0.3
        
        # Anger indicators
        anger_words = ["angry", "mad", "frustrated", "annoyed", "furious", "hate"]
        emotion_scores["anger"] = sum(1 for word in anger_words if word in text_lower) * 0.25
        
        # Fear indicators
        fear_words = ["anxious", "worried", "scared", "nervous", "panic", "afraid"]
        emotion_scores["fear"] = sum(1 for word in fear_words if word in text_lower) * 0.3
        
        # Normalize scores
        total_score = sum(emotion_scores.values())
        if total_score > 1:
            emotion_scores = {k: v/total_score for k, v in emotion_scores.items()}
        
        # Find primary emotion
        primary_emotion = max(emotion_scores.items(), key=lambda x: x[1])
        
        # Calculate sentiment
        sentiment = emotion_scores["joy"] - emotion_scores["sadness"] - emotion_scores["anger"] * 0.5
        sentiment = max(-1, min(1, sentiment))
        
        return {
            "primary": primary_emotion[0],
            "confidence": min(1.0, primary_emotion[1] + 0.5),
            "scores": emotion_scores,
            "sentiment": round(sentiment, 3)
        }
    
    def _fallback_analysis(self) -> Dict[str, Any]:
        """Fallback analysis when AI fails"""
        return {
            "primary_emotion": "neutral",
            "confidence": 0.5,
            "emotions": {
                "joy": 0.1,
                "sadness": 0.1,
                "anger": 0.1,
                "fear": 0.1,
                "surprise": 0.1,
                "neutral": 0.5
            },
            "sentiment_score": 0.0,
            "analysis_timestamp": datetime.utcnow().isoformat(),
            "note": "Fallback analysis used"
        }

class TherapyBot:
    """AI Therapy Bot using Vertex AI language models"""
    
    def __init__(self):
        self.project_id = os.getenv("GOOGLE_CLOUD_PROJECT_ID")
        self.location = "us-central1"
        
    async def generate_response(
        self, 
        user_message: str, 
        user_context: Dict[str, Any] = None,
        conversation_history: List[Dict] = None
    ) -> str:
        """
        Generate therapeutic response using Vertex AI
        """
        try:
            # Build context for the AI
            context = self._build_context(user_message, user_context, conversation_history)
            
            # For production, use Vertex AI's PaLM or Gemini API
            response = await self._generate_with_vertex_ai(context)
            
            return response
        except Exception as e:
            print(f"Error generating AI response: {e}")
            return self._fallback_response(user_message)
    
    def _build_context(
        self, 
        user_message: str, 
        user_context: Dict = None, 
        history: List[Dict] = None
    ) -> str:
        """Build context prompt for AI model"""
        
        context_parts = [
            "You are a compassionate AI mental health companion for MindBloom app.",
            "Your role is to provide supportive, empathetic responses that encourage self-reflection and well-being.",
            "Always be encouraging, non-judgmental, and suggest healthy coping strategies when appropriate.",
            "If someone expresses serious mental health concerns, gently suggest professional help.",
            "",
            f"User's message: {user_message}",
        ]
        
        if user_context:
            if user_context.get("recent_moods"):
                moods = user_context["recent_moods"][:3]  # Last 3 moods
                mood_info = ", ".join([f"{mood.get('mood_label', 'unknown')}" for mood in moods])
                context_parts.append(f"User's recent moods: {mood_info}")
        
        if history:
            context_parts.append("Recent conversation:")
            for msg in history[-3:]:  # Last 3 messages
                context_parts.append(f"User: {msg.get('user_message', '')}")
                context_parts.append(f"AI: {msg.get('ai_response', '')}")
        
        context_parts.append("\nPlease provide a helpful, empathetic response:")
        
        return "\n".join(context_parts)
    
    async def _generate_with_vertex_ai(self, context: str) -> str:
        """Generate response using Vertex AI - placeholder for actual implementation"""
        
        # This would use actual Vertex AI API
        # For now, providing contextual responses
        
        responses = {
            "anxiety": [
                "It sounds like you're experiencing some anxiety. That's completely understandable. Have you tried any breathing exercises? Sometimes taking slow, deep breaths can help calm your nervous system.",
                "Anxiety can feel overwhelming, but remember that it's temporary. What helps you feel more grounded? Maybe we could explore some coping strategies together.",
                "I hear that you're feeling anxious. It takes courage to acknowledge these feelings. What's one small thing you could do right now to feel a bit more at ease?"
            ],
            "sadness": [
                "I'm sorry you're feeling this way. It's okay to feel sad sometimes - it's a natural human emotion. Would you like to talk about what's contributing to these feelings?",
                "Sadness can be difficult to sit with. Thank you for sharing this with me. Remember that feelings are temporary, even when they feel overwhelming.",
                "It sounds like you're going through a tough time. Sometimes just acknowledging our feelings is the first step toward healing. How can I support you today?"
            ],
            "stress": [
                "Stress can really take a toll on us. What's been the biggest source of stress for you lately? Sometimes breaking things down into smaller parts can make them feel more manageable.",
                "I understand you're feeling stressed. That's a sign that you care about what's happening in your life. Let's think about what's within your control right now.",
                "Stress is your body's way of responding to challenges. Have you had a chance to take any breaks today? Even a few minutes of self-care can make a difference."
            ],
            "general": [
                "Thank you for sharing that with me. I'm here to listen and support you. How are you taking care of yourself today?",
                "I appreciate you opening up. It shows strength to reflect on your feelings. What would be most helpful for you right now?",
                "It sounds like you have a lot on your mind. Remember that it's okay to take things one step at a time. What's one thing you're grateful for today?"
            ]
        }
        
        # Simple keyword matching for demonstration
        context_lower = context.lower()
        
        if any(word in context_lower for word in ["anxious", "anxiety", "worried", "nervous"]):
            import random
            return random.choice(responses["anxiety"])
        elif any(word in context_lower for word in ["sad", "depressed", "down", "upset"]):
            import random
            return random.choice(responses["sadness"])
        elif any(word in context_lower for word in ["stress", "stressed", "overwhelmed", "pressure"]):
            import random
            return random.choice(responses["stress"])
        else:
            import random
            return random.choice(responses["general"])
    
    def _fallback_response(self, user_message: str) -> str:
        """Fallback response when AI generation fails"""
        return "I'm here to listen and support you. Sometimes technology has hiccups, but your feelings are always valid. How are you doing today?"

class InsightGenerator:
    """Generate personalized insights from user data"""
    
    def __init__(self):
        self.mood_analyzer = MoodAnalyzer()
    
    async def generate_weekly_insights(self, user_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate weekly insights from user's mood and journal data"""
        
        insights = []
        
        # Mood trend analysis
        if user_data.get("mood_entries"):
            mood_insight = self._analyze_mood_trends(user_data["mood_entries"])
            insights.append(mood_insight)
        
        # Journal analysis
        if user_data.get("journal_entries"):
            journal_insight = await self._analyze_journal_patterns(user_data["journal_entries"])
            insights.append(journal_insight)
        
        # Activity patterns
        if user_data.get("checkin_data"):
            activity_insight = self._analyze_activity_patterns(user_data["checkin_data"])
            insights.append(activity_insight)
        
        return insights
    
    def _analyze_mood_trends(self, mood_entries: List[Dict]) -> Dict[str, Any]:
        """Analyze mood trends and patterns"""
        
        if len(mood_entries) < 3:
            return {
                "type": "mood_trend",
                "title": "Keep tracking your mood! 📊",
                "description": "You're just getting started. Track your mood for a few more days to see meaningful patterns.",
                "category": "encouragement"
            }
        
        # Calculate trend
        recent_moods = [entry["mood_value"] for entry in mood_entries[-7:]]
        avg_recent = sum(recent_moods) / len(recent_moods)
        
        if avg_recent >= 4:
            return {
                "type": "mood_trend",
                "title": "Your mood is looking great! 🌟",
                "description": f"Your average mood this week is {avg_recent:.1f}/5. You're doing an excellent job taking care of your mental health.",
                "category": "positive"
            }
        elif avg_recent >= 3:
            return {
                "type": "mood_trend", 
                "title": "Steady as you go! 🎯",
                "description": f"Your mood has been stable around {avg_recent:.1f}/5. Consider what activities make you feel your best.",
                "category": "neutral"
            }
        else:
            return {
                "type": "mood_trend",
                "title": "Be gentle with yourself 💙",
                "description": "It looks like you've been having some challenging days. Remember that it's okay to have ups and downs.",
                "category": "supportive"
            }
    
    async def _analyze_journal_patterns(self, journal_entries: List[Dict]) -> Dict[str, Any]:
        """Analyze journal writing patterns"""
        
        if not journal_entries:
            return {
                "type": "journal_pattern",
                "title": "Start your journaling journey! ✍️",
                "description": "Writing down your thoughts can be incredibly therapeutic. Try starting with just a few sentences about your day.",
                "category": "encouragement"
            }
        
        # Analyze writing frequency
        recent_entries = journal_entries[-7:]  # Last week
        
        if len(recent_entries) >= 5:
            return {
                "type": "journal_pattern",
                "title": "You're on fire with journaling! 🔥",
                "description": f"You've written {len(recent_entries)} entries this week. This consistent reflection is great for your mental health.",
                "category": "positive"
            }
        elif len(recent_entries) >= 3:
            return {
                "type": "journal_pattern",
                "title": "Nice journaling rhythm! 📝",
                "description": "You're building a good habit with regular journaling. Try to keep this momentum going.",
                "category": "encouraging"
            }
        else:
            return {
                "type": "journal_pattern",
                "title": "Your journal misses you! 📖",
                "description": "Journaling can help process emotions and reduce stress. Even a few minutes of writing can make a difference.",
                "category": "gentle_reminder"
            }
    
    def _analyze_activity_patterns(self, checkin_data: List[Dict]) -> Dict[str, Any]:
        """Analyze daily check-in patterns"""
        
        if not checkin_data:
            return {
                "type": "activity_pattern",
                "title": "Start your daily check-ins! 📅",
                "description": "Daily check-ins help you stay connected with your feelings and build healthy habits.",
                "category": "encouragement"
            }
        
        # Calculate consistency
        recent_checkins = checkin_data[-7:]  # Last week
        consistency_rate = len(recent_checkins) / 7
        
        if consistency_rate >= 0.8:
            return {
                "type": "activity_pattern",
                "title": "Amazing consistency! 🏆",
                "description": f"You've checked in {len(recent_checkins)} out of 7 days this week. This routine is building a strong foundation for your mental wellness.",
                "category": "achievement"
            }
        elif consistency_rate >= 0.5:
            return {
                "type": "activity_pattern",
                "title": "Building good habits! 🌱",
                "description": "You're developing a nice routine with your check-ins. Try setting a daily reminder to keep the momentum going.",
                "category": "encouraging"
            }
        else:
            return {
                "type": "activity_pattern",
                "title": "Small steps count! 👣",
                "description": "Every check-in matters, even if it's not daily. What time of day works best for you to reflect on your wellness?",
                "category": "supportive"
            }

# Initialize global instances
mood_analyzer = MoodAnalyzer()
therapy_bot = TherapyBot()
insight_generator = InsightGenerator()

# Export for use in main.py
__all__ = ["mood_analyzer", "therapy_bot", "insight_generator"]