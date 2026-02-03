"""
YouTube Loader - Extract transcripts/captions from YouTube videos
"""
from typing import List
from langchain_core.documents import Document
import re


class YouTubeLoaderService:
    """Service to extract transcripts from YouTube videos"""
    
    def __init__(self):
        pass
    
    def extract_video_id(self, url: str) -> str:
        """
        Extract YouTube video ID from URL
        
        Args:
            url (str): YouTube URL
            
        Returns:
            str: Video ID
        """
        # Pattern for YouTube URLs
        patterns = [
            r'(?:youtube\.com\/watch\?v=)([^&\n]+)',
            r'(?:youtu\.be\/)([^&\n]+)',
            r'(?:youtube\.com\/embed\/)([^&\n]+)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        raise Exception("Invalid YouTube URL")
    
    def load_youtube_transcript(self, url: str) -> List[Document]:
        """
        Extract transcript/captions from a YouTube video
        
        Args:
            url (str): YouTube video URL
            
        Returns:
            List[Document]: List containing Document with transcript text
        """
        try:
            # Import youtube_transcript_api
            from youtube_transcript_api import YouTubeTranscriptApi
            from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
            
            # Extract video ID
            video_id = self.extract_video_id(url)
            
            # Create API instance
            ytt_api = YouTubeTranscriptApi()
            
            # Get list of available transcripts
            transcript_list = ytt_api.list(video_id)
            
            # Try to get transcript in order of preference
            transcript = None
            transcript_data = None
            
            try:
                # Try to find manually created English transcript first
                transcript = transcript_list.find_manually_created_transcript(['en'])
                transcript_data = transcript.fetch()
            except NoTranscriptFound:
                try:
                    # Try to find any manually created transcript
                    transcript = transcript_list.find_manually_created_transcript(
                        [t.language_code for t in transcript_list]
                    )
                    transcript_data = transcript.fetch()
                except NoTranscriptFound:
                    try:
                        # Try to find auto-generated English transcript
                        transcript = transcript_list.find_generated_transcript(['en'])
                        transcript_data = transcript.fetch()
                    except NoTranscriptFound:
                        # Try to find any auto-generated transcript
                        transcript = transcript_list.find_generated_transcript(
                            [t.language_code for t in transcript_list]
                        )
                        transcript_data = transcript.fetch()
            
            # Combine all transcript segments into one text
            # Handle both object attributes and dictionary access
            full_transcript = ' '.join([
                segment.text if hasattr(segment, 'text') else segment['text'] 
                for segment in transcript_data
            ])
            
            # Validate transcript
            if not full_transcript or len(full_transcript) < 50:
                raise Exception("Transcript is too short or empty")
            
            # Create document with metadata
            document = Document(
                page_content=full_transcript,
                metadata={
                    'source': url,
                    'source_type': 'youtube',
                    'video_id': video_id,
                    'language': transcript.language if transcript else 'unknown',
                    'language_code': transcript.language_code if transcript else 'unknown',
                    'is_generated': transcript.is_generated if transcript else False,
                    'transcript_length': len(full_transcript),
                    'segments_count': len(transcript_data)
                }
            )
            
            return [document]
            
        except TranscriptsDisabled:
            raise Exception("Transcripts are disabled for this video")
        except NoTranscriptFound:
            raise Exception("No transcript found for this video. The video may not have captions.")
        except Exception as e:
            raise Exception(f"Error loading YouTube transcript: {str(e)}")
    
    def validate_youtube_url(self, url: str) -> bool:
        """
        Validate if URL is a valid YouTube URL
        
        Args:
            url (str): URL to validate
            
        Returns:
            bool: True if valid YouTube URL, False otherwise
        """
        try:
            self.extract_video_id(url)
            return True
        except:
            return False
