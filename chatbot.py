import os
import json
from typing import List, Dict
from openai import OpenAI
from dotenv import load_dotenv
from function_definitions import FUNCTION_DEFINITIONS, FUNCTION_MAP

load_dotenv()

class CalChatbot:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.conversation_history = []
        self.system_message = {
            "role": "system",
            "content": """You are a helpful assistant that can help users manage their Cal.com calendar. 
            You can help them:
            1. Book new meetings by asking for date, time, attendee details
            2. View their scheduled events
            3. Cancel existing events
            4. Reschedule events
            
            When a user wants to book a meeting, first check available slots for their preferred date.
            Always be helpful and ask for clarification when needed.
            
            For booking meetings, you'll need:
            - Date (YYYY-MM-DD format)
            - Time (HH:MM format)
            - Attendee name
            - Attendee email
            - Optional: meeting title and notes
            
            When users mention times like "3pm today", convert them to the appropriate format.
            """
        }
        
    def add_message(self, role: str, content: str):
        """Add a message to the conversation history"""
        self.conversation_history.append({"role": role, "content": content})
    
    def process_function_call(self, function_call):
        """Process a function call from OpenAI"""
        function_name = function_call.name
        function_args = json.loads(function_call.arguments)
        
        if function_name in FUNCTION_MAP:
            try:
                result = FUNCTION_MAP[function_name](**function_args)
                return result
            except Exception as e:
                return f"Error executing {function_name}: {str(e)}"
        else:
            return f"Unknown function: {function_name}"
    
    def chat(self, user_message: str) -> str:
        """Main chat function that processes user input and returns response"""
        self.add_message("user", user_message)
        
        messages = [self.system_message] + self.conversation_history
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4.1",
                messages=messages,
                functions=FUNCTION_DEFINITIONS,
                function_call="auto",
                temperature=0.7,
                max_tokens=1500
            )
            
            message = response.choices[0].message
            
            if message.function_call:
                function_result = self.process_function_call(message.function_call)
                
                self.add_message("assistant", message.content or "")
                self.add_message("function", function_result)
                
                follow_up_response = self.client.chat.completions.create(
                    model="gpt-4.1",
                    messages=[self.system_message] + self.conversation_history,
                    temperature=0.7,
                    max_tokens=1500
                )
                
                assistant_response = follow_up_response.choices[0].message.content
                self.add_message("assistant", assistant_response)
                
                return assistant_response
            
            else:
                assistant_response = message.content
                self.add_message("assistant", assistant_response)
                return assistant_response
                
        except Exception as e:
            error_message = f"Sorry, I encountered an error: {str(e)}"
            self.add_message("assistant", error_message)
            return error_message
    
    def reset_conversation(self):
        """Reset the conversation history"""
        self.conversation_history = []

if __name__ == "__main__":
    chatbot = CalChatbot()
    
    print("Cal.com Chatbot initialized! Type 'quit' to exit.")
    print("You can ask me to:")
    print("- Book a meeting")
    print("- Show your scheduled events")
    print("- Cancel an event")
    print("- Reschedule an event")
    print()
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_input:
            continue
            
        response = chatbot.chat(user_input)
        print(f"Assistant: {response}")
        print()