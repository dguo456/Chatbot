from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
from chatbot import CalChatbot

app = FastAPI(title="Cal.com Chatbot API", version="1.0.0")

chatbot_instances = {}

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    response: str
    session_id: str

class SessionRequest(BaseModel):
    session_id: str

def get_or_create_chatbot(session_id: str) -> CalChatbot:
    """Get existing chatbot instance or create a new one for the session"""
    if session_id not in chatbot_instances:
        chatbot_instances[session_id] = CalChatbot()
    return chatbot_instances[session_id]

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Cal.com Chatbot API",
        "version": "1.0.0",
        "endpoints": {
            "chat": "POST /chat - Send a message to the chatbot",
            "reset": "POST /reset - Reset conversation history",
            "health": "GET /health - Check API health"
        }
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a message to the chatbot and get a response"""
    try:
        chatbot = get_or_create_chatbot(request.session_id)
        response = chatbot.chat(request.message)
        
        return ChatResponse(
            response=response,
            session_id=request.session_id
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@app.post("/reset")
async def reset_session(request: SessionRequest):
    """Reset the conversation history for a session"""
    try:
        if request.session_id in chatbot_instances:
            chatbot_instances[request.session_id].reset_conversation()
            return {"message": f"Session {request.session_id} reset successfully"}
        else:
            return {"message": f"No active session found for {request.session_id}"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error resetting session: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "active_sessions": len(chatbot_instances)
    }

@app.get("/sessions")
async def get_active_sessions():
    """Get list of active sessions"""
    return {
        "active_sessions": list(chatbot_instances.keys()),
        "total_sessions": len(chatbot_instances)
    }

if __name__ == "__main__":
    print("Starting Cal.com Chatbot API server...")
    print("API will be available at: http://localhost:8000")
    print("Interactive docs at: http://localhost:8000/docs")
    print("\nExample curl command:")
    print('curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d \'{"message": "Hello, I want to book a meeting"}\'')
    
    uvicorn.run(app, host="0.0.0.0", port=8000)