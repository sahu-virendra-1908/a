import whisper
import os

class TranscriptionService:
    def __init__(self):
        self.model_name = 'base'
        self.model = None
    
    def _load_model(self):
        try:
            self.model = whisper.load_model(self.model_name)
        except Exception as e:
            raise Exception(f"Error loading Whisper model: {e}")
    
    def transcribe_audio(self, audio_file_path):
        try:
            if not self.model:
                self._load_model()
            
            result = self.model.transcribe(audio_file_path)
            return result["text"].strip()
            
        except Exception as e:
            raise Exception(f"Transcription failed: {str(e)}")