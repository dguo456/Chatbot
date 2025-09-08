# Cal.com Chatbot

An interactive chatbot that integrates with Cal.com using OpenAI's function calling capabilities. This chatbot allows users to book meetings, view scheduled events, cancel appointments, and reschedule events through natural language conversations.

## Features

### Core Features
- ✅ **Book meetings** - Ask for available slots and book appointments
- ✅ **View scheduled events** - See all your upcoming meetings
- ✅ **Cancel events** - Cancel meetings by ID or by date/time
- ✅ **Reschedule events** - Move meetings to new time slots

### Bonus Features  
- ✅ **REST API** - Interact via HTTP endpoints
- ✅ **Streamlit Web UI** - User-friendly web interface
- ✅ **Session management** - Multiple concurrent conversations

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
The `.env` file is already configured with the provided API keys:
- OpenAI API key for function calling
- Cal.com API key for calendar integration

### 3. Run the Application

#### Option A: Command Line Interface
```bash
python chatbot.py
```

#### Option B: REST API Server
```bash
python api_server.py
```
Then access:
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs

#### Option C: Streamlit Web Interface (Recommended)
```bash
streamlit run streamlit_app.py
```
Then open: http://localhost:8501

## Usage Examples

### Chat Examples
- "I want to book a meeting"
- "Show me my scheduled events"
- "Cancel my meeting at 3pm today"
- "Reschedule my meeting with ID 123 to tomorrow at 2pm"
- "What time slots are available on 2024-01-15?"

### API Examples
```bash
# Send a chat message
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Book a meeting for tomorrow at 2pm"}'

# Reset conversation
curl -X POST "http://localhost:8000/reset" \
  -H "Content-Type: application/json" \
  -d '{"session_id": "default"}'
```

## Architecture

### Components
1. **cal_api.py** - Cal.com API integration
2. **function_definitions.py** - OpenAI function definitions and mappings  
3. **chatbot.py** - Core chatbot logic with function calling
4. **api_server.py** - FastAPI REST server
5. **streamlit_app.py** - Web UI interface

### Function Calling Integration
The chatbot uses OpenAI's function calling to:
- Determine user intent from natural language
- Extract parameters (dates, times, names, etc.)
- Execute appropriate Cal.com API calls
- Return formatted responses to users

## File Structure
```
chatbot/
├── .env                      # API keys (already configured)
├── requirements.txt          # Python dependencies
├── cal_api.py               # Cal.com API wrapper
├── function_definitions.py   # OpenAI function definitions
├── chatbot.py               # Core chatbot logic
├── api_server.py            # REST API server
├── streamlit_app.py         # Web interface
└── README.md                # This file
```

## Security Notes
- API keys are stored in `.env` file
- Use provided test keys only for this challenge
- Production deployment would require proper key management

## Dependencies
- **openai**: GPT function calling
- **requests**: HTTP API calls
- **python-dotenv**: Environment variable management  
- **fastapi**: REST API framework
- **uvicorn**: ASGI server
- **streamlit**: Web UI framework
- **pydantic**: Data validation