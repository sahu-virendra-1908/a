from portia.agents import Agent
from config.portia_config import get_portia_config
from datetime import datetime

class MeetingPrepAgent:
    def __init__(self):
        self.config = get_portia_config()
        self.agent = Agent(
            name="meeting_preparation_specialist",
            config=self.config,
            description="Expert in preparing comprehensive meeting briefings",
            system_prompt=self._get_system_prompt()
        )
    
    def _get_system_prompt(self):
        return """
        You are a professional meeting preparation specialist. Create comprehensive, 
        actionable meeting briefings that help users succeed in their meetings.
        """
    
    def prepare_meeting(self, meeting_details):
        try:
            prompt = self._create_preparation_prompt(meeting_details)
            result = self.agent.run(prompt)
            
            briefing = {
                'meeting_title': meeting_details.get('title', 'Untitled Meeting'),
                'briefing_content': result.content if hasattr(result, 'content') else str(result),
                'generated_at': datetime.now().isoformat()
            }
            
            return briefing
            
        except Exception as e:
            raise Exception(f"Meeting preparation failed: {str(e)}")
    
    def _create_preparation_prompt(self, meeting_details):
        attendees_str = ', '.join(meeting_details.get('attendees', []))
        
        return f"""
        Prepare a comprehensive meeting briefing:

        MEETING DETAILS:
        - Title: {meeting_details.get('title', 'Untitled Meeting')}
        - Date: {meeting_details.get('date', 'Not specified')}
        - Time: {meeting_details.get('time', 'Not specified')}
        - Attendees: {attendees_str}
        - Objective: {meeting_details.get('objective', 'General discussion')}

        Include:
        - Executive Summary
        - Attendee Research
        - Strategic Talking Points
        - Industry Context
        - Recommended Approach

        Format as a professional briefing document.
        """