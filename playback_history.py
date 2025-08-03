"""
Playback History using Stack (LIFO)
Implements playback history with undo functionality for recently played songs.

Key Features:
- Stack-based implementation for LIFO (Last In, First Out) behavior
- Efficient undo operations for recent playback
- Memory management with configurable history size
- Integration with playlist engine
"""

from typing import Optional, List
from song import Song

class PlaybackHistory:
    """
    Stack-based implementation for managing playback history.
    
    Supports undo functionality where users can re-queue recently played songs
    back to their current playlist. Uses LIFO principle for intuitive undo behavior.
    """
    
    def __init__(self, max_history: int = 50):
        """
        Initialize playback history stack.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            max_history: Maximum number of songs to keep in history
        """
        self.history_stack: List[Song] = []
        self.max_history = max_history
    
    def add_played_song(self, song: Song) -> None:
        """
        Add a song to playback history when it's played.
        
        Time Complexity: O(1) amortized (O(n) worst case when stack is full)
        Space Complexity: O(1)
        
        Args:
            song: Song that was just played
            
        Note:
            - Marks song as played with timestamp
            - Maintains stack size limit by removing oldest entries
        """
        # Mark song as played
        song.play()
        
        # Add to top of stack
        self.history_stack.append(song)
        
        # Maintain stack size limit
        if len(self.history_stack) > self.max_history:
            # Remove from bottom (oldest entries)
            self.history_stack.pop(0)  # This is O(n) but happens rarely
    
    def undo_last_play(self) -> Optional[Song]:
        """
        Remove and return the most recently played song from history.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Returns:
            Most recently played song or None if history is empty
            
        Usage:
            This song can be re-added to the current playlist
        """
        if self.is_empty():
            return None
        
        return self.history_stack.pop()
    
    def peek_last_played(self) -> Optional[Song]:
        """
        View the most recently played song without removing it.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Returns:
            Most recently played song or None if history is empty
        """
        if self.is_empty():
            return None
        
        return self.history_stack[-1]
    
    def get_recent_history(self, count: int = 10) -> List[Song]:
        """
        Get the most recent played songs.
        
        Time Complexity: O(min(count, n)) where n is history size
        Space Complexity: O(min(count, n))
        
        Args:
            count: Number of recent songs to return
            
        Returns:
            List of recent songs (most recent first)
        """
        if self.is_empty():
            return []
        
        # Return the last 'count' songs in reverse order (most recent first)
        return self.history_stack[-count:][::-1]
    
    def clear_history(self) -> None:
        """
        Clear all playback history.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.history_stack.clear()
    
    def is_empty(self) -> bool:
        """
        Check if history is empty.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.history_stack) == 0
    
    def size(self) -> int:
        """
        Get number of songs in history.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.history_stack)
    
    def get_all_history(self) -> List[Song]:
        """
        Get complete playback history.
        
        Time Complexity: O(n) where n is history size
        Space Complexity: O(n)
        
        Returns:
            List of all songs in history (most recent last)
        """
        return self.history_stack.copy()
    
    def find_song_in_history(self, song: Song) -> int:
        """
        Find the most recent position of a song in history.
        
        Time Complexity: O(n) where n is history size
        Space Complexity: O(1)
        
        Args:
            song: Song to find
            
        Returns:
            Index from the top of stack (0 = most recent) or -1 if not found
        """
        try:
            # Find from the end (most recent)
            for i in range(len(self.history_stack) - 1, -1, -1):
                if self.history_stack[i] == song:
                    return len(self.history_stack) - 1 - i
            return -1
        except:
            return -1
    
    def remove_song_from_history(self, song: Song) -> bool:
        """
        Remove all instances of a song from history.
        
        Time Complexity: O(n) where n is history size
        Space Complexity: O(1)
        
        Args:
            song: Song to remove
            
        Returns:
            True if song was found and removed, False otherwise
        """
        original_size = len(self.history_stack)
        self.history_stack = [s for s in self.history_stack if s != song]
        return len(self.history_stack) < original_size
    
    def get_statistics(self) -> dict:
        """
        Get playback history statistics.
        
        Time Complexity: O(n) where n is history size
        Space Complexity: O(k) where k is number of unique songs
        
        Returns:
            Dictionary with history statistics
        """
        if self.is_empty():
            return {
                'total_plays': 0,
                'unique_songs': 0,
                'most_played_song': None,
                'total_duration': 0
            }
        
        # Count song plays
        song_counts = {}
        total_duration = 0
        
        for song in self.history_stack:
            song_counts[song.song_id] = song_counts.get(song.song_id, 0) + 1
            total_duration += song.duration
        
        # Find most played song
        most_played_id = max(song_counts.keys(), key=lambda k: song_counts[k])
        most_played_song = next(s for s in self.history_stack if s.song_id == most_played_id)
        
        return {
            'total_plays': len(self.history_stack),
            'unique_songs': len(song_counts),
            'most_played_song': most_played_song,
            'most_play_count': song_counts[most_played_id],
            'total_duration': total_duration
        }
    
    def __len__(self) -> int:
        """
        Get history size.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.history_stack)
    
    def __str__(self) -> str:
        """
        String representation of playback history.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if self.is_empty():
            return "Playback history is empty"
        
        recent_songs = self.get_recent_history(5)
        songs_str = "\n".join([f"{i+1}. {song}" for i, song in enumerate(recent_songs)])
        return f"Recent Playback History ({len(self.history_stack)} total):\n{songs_str}"
