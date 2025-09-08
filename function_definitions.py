from datetime import datetime, timedelta
import json
from cal_api import CalComAPI

cal_api = CalComAPI()

def get_available_slots_function(date: str, duration: int = 30) -> str:
    """Get available time slots for booking on a specific date"""
    try:
        event_types = cal_api.get_event_types()
        if not event_types:
            return "No event types found"
        
        event_type_id = event_types[0]["id"]
        
        start_time = f"{date}T00:00:00Z"
        end_time = f"{date}T23:59:59Z"
        
        slots = cal_api.get_available_slots(event_type_id, start_time, end_time)
        
        if not slots:
            return f"No available slots found for {date}"
        
        slot_list = []
        for slot in slots[:10]:  # Limit to first 10 slots
            time_str = datetime.fromisoformat(slot.replace('Z', '+00:00')).strftime('%H:%M')
            slot_list.append(time_str)
        
        return f"Available slots for {date}: {', '.join(slot_list)}"
    
    except Exception as e:
        return f"Error fetching available slots: {str(e)}"

def book_meeting_function(date: str, time: str, attendee_email: str, 
                         attendee_name: str, title: str = None, notes: str = None) -> str:
    """Book a meeting at the specified date and time"""
    try:
        event_types = cal_api.get_event_types()
        if not event_types:
            return "No event types found"
        
        event_type_id = event_types[0]["id"]
        
        start_datetime = f"{date}T{time}:00Z"
        
        booking = cal_api.create_booking(
            event_type_id=event_type_id,
            start=start_datetime,
            attendee_email=attendee_email,
            attendee_name=attendee_name,
            title=title,
            notes=notes
        )
        
        if booking:
            return f"Meeting booked successfully! Booking ID: {booking.get('id', 'N/A')}"
        else:
            return "Failed to book the meeting. Please try another time slot."
    
    except Exception as e:
        return f"Error booking meeting: {str(e)}"

def get_scheduled_events_function() -> str:
    """Get all scheduled events/bookings"""
    try:
        bookings = cal_api.get_bookings()
        
        if not bookings:
            return "No scheduled events found"
        
        event_list = []
        for booking in bookings:
            start_time = datetime.fromisoformat(booking["startTime"].replace('Z', '+00:00'))
            formatted_time = start_time.strftime('%Y-%m-%d %H:%M')
            title = booking.get("title", "Meeting")
            booking_id = booking.get("id", "N/A")
            event_list.append(f"• {title} on {formatted_time} (ID: {booking_id})")
        
        return f"Your scheduled events:\n" + "\n".join(event_list)
    
    except Exception as e:
        return f"Error fetching scheduled events: {str(e)}"

def cancel_event_function(booking_id: int, reason: str = "Cancelled by user") -> str:
    """Cancel a specific event by booking ID"""
    try:
        success = cal_api.cancel_booking(booking_id, reason)
        
        if success:
            return f"Event with ID {booking_id} has been cancelled successfully"
        else:
            return f"Failed to cancel event with ID {booking_id}"
    
    except Exception as e:
        return f"Error cancelling event: {str(e)}"

def find_and_cancel_event_function(date: str, time: str) -> str:
    """Find and cancel an event at a specific date and time"""
    try:
        bookings = cal_api.get_bookings()
        
        target_datetime = f"{date}T{time}"
        
        for booking in bookings:
            booking_start = booking["startTime"][:16]  # Get YYYY-MM-DDTHH:MM part
            if booking_start == target_datetime:
                booking_id = booking["id"]
                success = cal_api.cancel_booking(booking_id)
                if success:
                    return f"Event on {date} at {time} has been cancelled successfully"
                else:
                    return f"Found event but failed to cancel it"
        
        return f"No event found on {date} at {time}"
    
    except Exception as e:
        return f"Error finding and cancelling event: {str(e)}"

def reschedule_event_function(booking_id: int, new_date: str, new_time: str) -> str:
    """Reschedule an event to a new date and time"""
    try:
        new_start_time = f"{new_date}T{new_time}:00Z"
        
        result = cal_api.reschedule_booking(booking_id, new_start_time)
        
        if result:
            return f"Event with ID {booking_id} has been rescheduled to {new_date} at {new_time}"
        else:
            return f"Failed to reschedule event with ID {booking_id}"
    
    except Exception as e:
        return f"Error rescheduling event: {str(e)}"

# OpenAI function definitions
FUNCTION_DEFINITIONS = [
    {
        "name": "get_available_slots",
        "description": "Get available time slots for booking meetings on a specific date",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format"
                },
                "duration": {
                    "type": "integer",
                    "description": "Meeting duration in minutes (default: 30)"
                }
            },
            "required": ["date"]
        }
    },
    {
        "name": "book_meeting",
        "description": "Book a meeting at a specific date and time",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format"
                },
                "time": {
                    "type": "string",
                    "description": "Time in HH:MM format (24-hour)"
                },
                "attendee_email": {
                    "type": "string",
                    "description": "Email address of the attendee"
                },
                "attendee_name": {
                    "type": "string",
                    "description": "Name of the attendee"
                },
                "title": {
                    "type": "string",
                    "description": "Meeting title (optional)"
                },
                "notes": {
                    "type": "string",
                    "description": "Meeting notes or description (optional)"
                }
            },
            "required": ["date", "time", "attendee_email", "attendee_name"]
        }
    },
    {
        "name": "get_scheduled_events",
        "description": "Get all scheduled events and meetings",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "cancel_event",
        "description": "Cancel a specific event by booking ID",
        "parameters": {
            "type": "object",
            "properties": {
                "booking_id": {
                    "type": "integer",
                    "description": "The ID of the booking to cancel"
                },
                "reason": {
                    "type": "string",
                    "description": "Reason for cancellation (optional)"
                }
            },
            "required": ["booking_id"]
        }
    },
    {
        "name": "find_and_cancel_event",
        "description": "Find and cancel an event at a specific date and time",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format"
                },
                "time": {
                    "type": "string",
                    "description": "Time in HH:MM format (24-hour)"
                }
            },
            "required": ["date", "time"]
        }
    },
    {
        "name": "reschedule_event",
        "description": "Reschedule an event to a new date and time",
        "parameters": {
            "type": "object",
            "properties": {
                "booking_id": {
                    "type": "integer",
                    "description": "The ID of the booking to reschedule"
                },
                "new_date": {
                    "type": "string",
                    "description": "New date in YYYY-MM-DD format"
                },
                "new_time": {
                    "type": "string",
                    "description": "New time in HH:MM format (24-hour)"
                }
            },
            "required": ["booking_id", "new_date", "new_time"]
        }
    }
]

# Function mapping for execution
FUNCTION_MAP = {
    "get_available_slots": get_available_slots_function,
    "book_meeting": book_meeting_function,
    "get_scheduled_events": get_scheduled_events_function,
    "cancel_event": cancel_event_function,
    "find_and_cancel_event": find_and_cancel_event_function,
    "reschedule_event": reschedule_event_function
}