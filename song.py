"""
Song Data Model
A simple class to represent a song with metadata.

Time Complexity: O(1) for all operations
Space Complexity: O(1) per song instance
"""

from datetime import datetime
from typing import Optional

class Song:
    """
    Represents a song with metadata including title, artist, duration, and timestamps.
    
    Attributes:
        song_id (str): Unique identifier for the song
        title (str): Song title
        artist (str): Artist name
        duration (int): Duration in seconds
        rating (int): User rating (1-5 stars)
        added_at (datetime): When the song was added
        last_played (datetime): When the song was last played
    """
    
    def __init__(self, song_id: str, title: str, artist: str, duration: int, rating: int = 0):
        """
        Initialize a song instance.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            song_id: Unique identifier
            title: Song title
            artist: Artist name
            duration: Duration in seconds
            rating: User rating (0-5, default 0)
        """
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.duration = duration
        self.rating = rating
        self.play_count = 0  # Track how many times song has been played
        self.added_at = datetime.now()
        self.last_played: Optional[datetime] = None
    
    def play(self):
        """
        Mark the song as played by updating last_played timestamp and incrementing play count.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.last_played = datetime.now()
        self.play_count += 1
    
    def set_rating(self, rating: int):
        """
        Set user rating for the song.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            rating: Rating between 1-5
        
        Raises:
            ValueError: If rating is not between 1-5
        """
        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5")
        self.rating = rating
    
    def get_metadata(self) -> dict:
        """
        Get song metadata as dictionary.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Returns:
            Dictionary containing song metadata
        """
        return {
            'song_id': self.song_id,
            'title': self.title,
            'artist': self.artist,
            'duration': self.duration,
            'rating': self.rating,
            'play_count': self.play_count,
            'added_at': self.added_at,
            'last_played': self.last_played
        }
    
    def __str__(self) -> str:
        """
        String representation of the song.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return f"{self.title} by {self.artist} ({self.duration}s) - Rating: {self.rating}/5"
    
    def __repr__(self) -> str:
        """
        Detailed string representation for debugging.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return f"Song(id='{self.song_id}', title='{self.title}', artist='{self.artist}', duration={self.duration}, rating={self.rating})"
    
    def __eq__(self, other) -> bool:
        """
        Check equality based on song_id.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if not isinstance(other, Song):
            return False
        return self.song_id == other.song_id
    
    def __hash__(self) -> int:
        """
        Hash function for song (based on song_id).
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return hash(self.song_id)
