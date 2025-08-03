"""
Playlist Engine using Doubly Linked Lists
Implements playlist functionality with efficient add, delete, move, and reverse operations.

Key Features:
- Doubly linked list implementation for O(1) insertion/deletion at any position
- Support for song reordering and playlist reversal
- Memory-efficient with only necessary pointers
"""

from typing import Optional, List
from song import Song

class PlaylistNode:
    """
    Node for doubly linked list implementation.
    
    Each node contains a song and pointers to previous and next nodes.
    """
    
    def __init__(self, song: Song):
        """
        Initialize playlist node.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.song = song
        self.prev: Optional['PlaylistNode'] = None
        self.next: Optional['PlaylistNode'] = None

class Playlist:
    """
    Doubly Linked List implementation for playlist management.
    
    Supports efficient operations for playlist manipulation including:
    - Adding songs at any position
    - Deleting songs by index or song object
    - Moving songs between positions
    - Reversing entire playlist
    """
    
    def __init__(self, name: str = "My Playlist"):
        """
        Initialize empty playlist.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.name = name
        self.head: Optional[PlaylistNode] = None
        self.tail: Optional[PlaylistNode] = None
        self.size = 0
    
    def add_song(self, song: Song, position: Optional[int] = None) -> bool:
        """
        Add song to playlist at specified position (or end if no position given).
        
        Time Complexity: O(n) where n is the position (O(1) for append)
        Space Complexity: O(1)
        
        Args:
            song: Song object to add
            position: Optional position to insert (0-indexed), None for append
            
        Returns:
            True if successful, False otherwise
        """
        try:
            new_node = PlaylistNode(song)
            
            # Empty playlist
            if self.size == 0:
                self.head = self.tail = new_node
                self.size = 1
                return True
            
            # Append to end (default behavior)
            if position is None or position >= self.size:
                new_node.prev = self.tail
                if self.tail:
                    self.tail.next = new_node
                self.tail = new_node
                self.size += 1
                return True
            
            # Insert at beginning
            if position <= 0:
                new_node.next = self.head
                if self.head:
                    self.head.prev = new_node
                self.head = new_node
                self.size += 1
                return True
            
            # Insert at middle position
            current = self._get_node_at_index(position)
            if current:
                new_node.next = current
                new_node.prev = current.prev
                if current.prev:
                    current.prev.next = new_node
                current.prev = new_node
                self.size += 1
                return True
            
            return False
            
        except Exception:
            return False
    
    def delete_song(self, index: int) -> Optional[Song]:
        """
        Delete song at specified index.
        
        Time Complexity: O(n) where n is the index
        Space Complexity: O(1)
        
        Args:
            index: Index of song to delete (0-indexed)
            
        Returns:
            Deleted song object or None if index invalid
        """
        if not 0 <= index < self.size:
            return None
        
        node_to_delete = self._get_node_at_index(index)
        if not node_to_delete:
            return None
        
        deleted_song = node_to_delete.song
        
        # Single node
        if self.size == 1:
            self.head = self.tail = None
        # Delete head
        elif node_to_delete == self.head and self.head:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
        # Delete tail
        elif node_to_delete == self.tail and self.tail:
            if self.tail.prev:
                self.tail = self.tail.prev
                self.tail.next = None
        # Delete middle node
        else:
            if node_to_delete.prev:
                node_to_delete.prev.next = node_to_delete.next
            if node_to_delete.next:
                node_to_delete.next.prev = node_to_delete.prev
        
        self.size -= 1
        return deleted_song
    
    def move_song(self, from_index: int, to_index: int) -> bool:
        """
        Move song from one position to another.
        
        Time Complexity: O(n) where n is max(from_index, to_index)
        Space Complexity: O(1)
        
        Args:
            from_index: Current position of song
            to_index: Target position for song
            
        Returns:
            True if successful, False otherwise
        """
        if not (0 <= from_index < self.size and 0 <= to_index < self.size):
            return False
        
        if from_index == to_index:
            return True
        
        # Extract song and re-insert
        song = self.delete_song(from_index)
        if song:
            # Adjust target index if it's after the deleted position
            if to_index > from_index:
                to_index -= 1
            return self.add_song(song, to_index)
        
        return False
    
    def reverse_playlist(self) -> bool:
        """
        Reverse the entire playlist in-place.
        
        Time Complexity: O(n) where n is the number of songs
        Space Complexity: O(1)
        
        Returns:
            True if successful
        """
        if self.size <= 1:
            return True
        
        current = self.head
        
        # Swap next and prev pointers for all nodes
        while current:
            current.next, current.prev = current.prev, current.next
            current = current.prev  # Move to next node (originally prev)
        
        # Swap head and tail
        self.head, self.tail = self.tail, self.head
        
        return True
    
    def get_songs(self) -> List[Song]:
        """
        Get all songs in playlist as a list.
        
        Time Complexity: O(n) where n is the number of songs
        Space Complexity: O(n) for the output list
        
        Returns:
            List of songs in playlist order
        """
        songs = []
        current = self.head
        while current:
            songs.append(current.song)
            current = current.next
        return songs
    
    def get_song_at_index(self, index: int) -> Optional[Song]:
        """
        Get song at specified index.
        
        Time Complexity: O(n) where n is the index
        Space Complexity: O(1)
        
        Args:
            index: Index of song to retrieve
            
        Returns:
            Song at index or None if invalid index
        """
        node = self._get_node_at_index(index)
        return node.song if node else None
    
    def find_song_index(self, song: Song) -> int:
        """
        Find index of given song in playlist.
        
        Time Complexity: O(n) where n is the number of songs
        Space Complexity: O(1)
        
        Args:
            song: Song to find
            
        Returns:
            Index of song or -1 if not found
        """
        current = self.head
        index = 0
        while current:
            if current.song == song:
                return index
            current = current.next
            index += 1
        return -1
    
    def clear(self):
        """
        Clear all songs from playlist.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.head = self.tail = None
        self.size = 0
    
    def is_empty(self) -> bool:
        """
        Check if playlist is empty.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.size == 0
    
    def _get_node_at_index(self, index: int) -> Optional[PlaylistNode]:
        """
        Internal helper to get node at specified index.
        
        Time Complexity: O(n) where n is the index
        Space Complexity: O(1)
        
        Optimization: Starts from head or tail based on which is closer
        """
        if not 0 <= index < self.size:
            return None
        
        # Optimize by starting from the closer end
        if index < self.size // 2:
            # Start from head
            current = self.head
            for _ in range(index):
                if current:
                    current = current.next
        else:
            # Start from tail
            current = self.tail
            for _ in range(self.size - 1 - index):
                if current:
                    current = current.prev
        
        return current
    
    def __len__(self) -> int:
        """
        Get playlist size.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.size
    
    def __str__(self) -> str:
        """
        String representation of playlist.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if self.is_empty():
            return f"Playlist '{self.name}' is empty"
        
        songs_str = "\n".join([f"{i+1}. {song}" for i, song in enumerate(self.get_songs())])
        return f"Playlist '{self.name}' ({self.size} songs):\n{songs_str}"
