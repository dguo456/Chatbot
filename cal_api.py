import requests
import os
from datetime import datetime, timezone
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

class CalComAPI:
    def __init__(self):
        self.api_key = os.getenv("CAL_COM_API_KEY")
        self.base_url = "https://api.cal.com/v2"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def get_event_types(self) -> List[Dict]:
        """Get all event types for the authenticated user"""
        try:
            response = requests.get(
                f"{self.base_url}/event-types",
                headers=self.headers
            )
            response.raise_for_status()
            return response.json().get("data", [])
        except requests.exceptions.RequestException as e:
            print(f"Error fetching event types: {e}")
            return []
    
    def get_available_slots(self, event_type_id: int, start_time: str, end_time: str) -> List[Dict]:
        """Get available slots for an event type within a time range"""
        try:
            params = {
                "eventTypeId": event_type_id,
                "startTime": start_time,
                "endTime": end_time
            }
            response = requests.get(
                f"{self.base_url}/slots/available",
                headers=self.headers,
                params=params
            )
            response.raise_for_status()
            return response.json().get("data", {}).get("slots", [])
        except requests.exceptions.RequestException as e:
            print(f"Error fetching available slots: {e}")
            return []
    
    def create_booking(self, event_type_id: int, start: str, attendee_email: str, 
                      attendee_name: str, title: str = None, notes: str = None) -> Optional[Dict]:
        """Create a new booking"""
        try:
            booking_data = {
                "eventTypeId": event_type_id,
                "start": start,
                "attendee": {
                    "name": attendee_name,
                    "email": attendee_email
                },
                "meetingUrl": "https://meet.google.com/generated-link"
            }
            
            if title:
                booking_data["title"] = title
            if notes:
                booking_data["notes"] = notes
                
            response = requests.post(
                f"{self.base_url}/bookings",
                headers=self.headers,
                json=booking_data
            )
            response.raise_for_status()
            return response.json().get("data")
        except requests.exceptions.RequestException as e:
            print(f"Error creating booking: {e}")
            return None
    
    def get_bookings(self, status: str = "upcoming") -> List[Dict]:
        """Get bookings for the authenticated user"""
        try:
            params = {"status": status}
            response = requests.get(
                f"{self.base_url}/bookings",
                headers=self.headers,
                params=params
            )
            response.raise_for_status()
            return response.json().get("data", [])
        except requests.exceptions.RequestException as e:
            print(f"Error fetching bookings: {e}")
            return []
    
    def cancel_booking(self, booking_id: int, reason: str = "Cancelled by user") -> bool:
        """Cancel a booking"""
        try:
            cancel_data = {
                "reason": reason
            }
            response = requests.delete(
                f"{self.base_url}/bookings/{booking_id}",
                headers=self.headers,
                json=cancel_data
            )
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"Error cancelling booking: {e}")
            return False
    
    def reschedule_booking(self, booking_id: int, new_start_time: str) -> Optional[Dict]:
        """Reschedule a booking to a new time"""
        try:
            reschedule_data = {
                "start": new_start_time
            }
            response = requests.patch(
                f"{self.base_url}/bookings/{booking_id}",
                headers=self.headers,
                json=reschedule_data
            )
            response.raise_for_status()
            return response.json().get("data")
        except requests.exceptions.RequestException as e:
            print(f"Error rescheduling booking: {e}")
            return None