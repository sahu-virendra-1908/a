from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
from dotenv import load_dotenv

from agents.meeting_prep_agent import MeetingPrepAgent
from agents.meeting_summary_agent import MeetingSummaryAgent
from services.email_service import EmailService
from services.transcription_service import TranscriptionService

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')
CORS(app)

os.makedirs('uploads', exist_ok=True)
os.makedirs('logs', exist_ok=True)

email_service = EmailService()
transcription_service = TranscriptionService()
meeting_prep_agent = MeetingPrepAgent()
meeting_summary_agent = MeetingSummaryAgent()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/meeting-prep')
def meeting_prep_page():
    return render_template('meeting-prep.html')

@app.route('/meeting-summary')
def meeting_summary_page():
    return render_template('meeting-summary.html')

@app.route('/api/prepare-meeting', methods=['POST'])
def prepare_meeting():
    try:
        data = request.get_json()
        meeting_details = data.get('meeting_details', {})
        
        briefing = meeting_prep_agent.prepare_meeting(meeting_details)
        
        return jsonify({
            'success': True, 
            'briefing': briefing,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/summarize-meeting', methods=['POST'])
def summarize_meeting():
    try:
        if 'audio_file' not in request.files:
            return jsonify({'success': False, 'error': 'No audio file provided'})
        
        audio_file = request.files['audio_file']
        recipients = request.form.get('recipients', '').split(',')
        meeting_title = request.form.get('meeting_title', 'Meeting Summary')
        
        if audio_file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'})
        
        # Save file temporarily
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{audio_file.filename}"
        filepath = os.path.join('uploads', filename)
        audio_file.save(filepath)
        
        try:
            # Transcribe audio
            transcript = transcription_service.transcribe_audio(filepath)
            
            # Generate summary
            summary = meeting_summary_agent.summarize_meeting(transcript, meeting_title)
            
            # Send email if recipients provided
            email_sent = False
            if recipients and recipients[0].strip():
                email_sent = email_service.send_summary_email(
                    summary, 
                    [r.strip() for r in recipients if r.strip()], 
                    meeting_title
                )
            
            return jsonify({
                'success': True,
                'summary': summary,
                'transcript': transcript,
                'email_sent': email_sent
            })
            
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)
                
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)