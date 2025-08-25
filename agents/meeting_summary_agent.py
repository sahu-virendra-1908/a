from portia.agents import Agent
from config.portia_config import get_portia_config
from datetime import datetime

class MeetingSummaryAgent:
    def __init__(self):
        self.config = get_portia_config()
        self.agent = Agent(
            name="meeting_summary_specialist",
            config=self.config,
            description="Expert in creating actionable meeting summaries",
            system_prompt=self._get_system_prompt()
        )
    
    def _get_system_prompt(self):
        return """
        You are a professional meeting summarization specialist. Create
        clear, actionable meeting summaries from transcripts.
        """
    
    def summarize_meeting(self, transcript, meeting_title="Meeting Summary"):
        try:
            prompt = self._create_summary_prompt(transcript, meeting_title)
            result = self.agent.run(prompt)
            
            summary = {
                'meeting_title': meeting_title,
                'summary_content': result.content if hasattr(result, 'content') else str(result),
                'generated_at': datetime.now().isoformat()
            }
            
            return summary
            
        except Exception as e:
            raise Exception(f"Meeting summarization failed: {str(e)}")
    
    def _create_summary_prompt(self, transcript, meeting_title):
        return f"""
        Create a comprehensive summary of this meeting:

        MEETING: {meeting_title}
        DATE: {datetime.now().strftime('%Y-%m-%d')}

        TRANSCRIPT:
        {transcript}

        Include:
        - Executive Summary
        - Key Decisions Made
        - Action Items
        - Important Discussion Points
        - Follow-up Requirements
        - Next Steps

        Format professionally for email distribution.
        """