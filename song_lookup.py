"""
Instant Song Lookup using HashMap
Implements O(1) average-case song lookup by ID or title with synchronization capabilities.

Key Features:
- HashMap implementation for constant-time song lookup
- Dual indexing: by song_id and title
- Synchronization with playlist engine updates
- Metadata caching for fast access
- Collision handling and load factor management
"""

from typing import Optional, Dict, List, Set
from song import Song

class SongLookup:
    """
    HashMap-based song lookup system for instant metadata retrieval.
    
    Provides O(1) average-case lookup time for songs by ID or title.
    Maintains synchronization with other system components.
    """
    
    def __init__(self):
        """
        Initialize song lookup system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        # Primary hash map: song_id -> Song
        self.id_to_song: Dict[str, Song] = {}
        
        # Secondary hash map: title -> Song (for title-based search)
        # Note: Multiple songs can have same title, so we store sets
        self.title_to_songs: Dict[str, Set[Song]] = {}
        
        # Cache for frequently accessed metadata
        self.metadata_cache: Dict[str, dict] = {}
        
        # Statistics
        self.lookup_count = 0
        self.cache_hits = 0
    
    def add_song(self, song: Song) -> bool:
        """
        Add song to lookup system.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        
        Args:
            song: Song to add
            
        Returns:
            True if added successfully, False if song_id already exists
        """
        # Check if song ID already exists
        if song.song_id in self.id_to_song:
            return False
        
        # Add to primary hash map
        self.id_to_song[song.song_id] = song
        
        # Add to title-based hash map
        title_key = song.title.lower().strip()  # Normalize title for lookup
        if title_key not in self.title_to_songs:
            self.title_to_songs[title_key] = set()
        self.title_to_songs[title_key].add(song)
        
        # Cache metadata
        self.metadata_cache[song.song_id] = song.get_metadata()
        
        return True
    
    def remove_song(self, song_id: str) -> bool:
        """
        Remove song from lookup system.
        
        Time Complexity: O(1) average case for ID lookup, O(k) for title cleanup
        Space Complexity: O(1)
        
        Args:
            song_id: ID of song to remove
            
        Returns:
            True if removed successfully, False if not found
        """
        if song_id not in self.id_to_song:
            return False
        
        song = self.id_to_song[song_id]
        
        # Remove from primary hash map
        del self.id_to_song[song_id]
        
        # Remove from title-based hash map
        title_key = song.title.lower().strip()
        if title_key in self.title_to_songs:
            self.title_to_songs[title_key].discard(song)
            # Clean up empty sets
            if not self.title_to_songs[title_key]:
                del self.title_to_songs[title_key]
        
        # Remove from cache
        if song_id in self.metadata_cache:
            del self.metadata_cache[song_id]
        
        return True
    
    def get_song_by_id(self, song_id: str) -> Optional[Song]:
        """
        Get song by its unique ID.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        
        Args:
            song_id: Unique song identifier
            
        Returns:
            Song object or None if not found
        """
        self.lookup_count += 1
        return self.id_to_song.get(song_id)
    
    def get_songs_by_title(self, title: str) -> List[Song]:
        """
        Get all songs with given title.
        
        Time Complexity: O(1) average case + O(k) where k is number of songs with same title
        Space Complexity: O(k)
        
        Args:
            title: Song title to search for
            
        Returns:
            List of songs with matching title
        """
        self.lookup_count += 1
        title_key = title.lower().strip()
        
        if title_key not in self.title_to_songs:
            return []
        
        return list(self.title_to_songs[title_key])
    
    def get_metadata_by_id(self, song_id: str) -> Optional[dict]:
        """
        Get song metadata by ID with caching.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        
        Args:
            song_id: Song identifier
            
        Returns:
            Metadata dictionary or None if not found
        """
        self.lookup_count += 1
        
        # Try cache first
        if song_id in self.metadata_cache:
            self.cache_hits += 1
            return self.metadata_cache[song_id].copy()
        
        # Fallback to direct song lookup
        song = self.get_song_by_id(song_id)
        if song:
            metadata = song.get_metadata()
            # Update cache
            self.metadata_cache[song_id] = metadata
            return metadata
        
        return None
    
    def update_song_metadata(self, song_id: str, **kwargs) -> bool:
        """
        Update song metadata and sync cache.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        
        Args:
            song_id: Song to update
            **kwargs: Metadata fields to update
            
        Returns:
            True if updated successfully
        """
        song = self.get_song_by_id(song_id)
        if not song:
            return False
        
        # Update song fields
        old_title = song.title
        for key, value in kwargs.items():
            if hasattr(song, key):
                setattr(song, key, value)
        
        # If title changed, update title-based lookup
        if 'title' in kwargs and kwargs['title'] != old_title:
            self._update_title_index(song, old_title, song.title)
        
        # Update cache
        self.metadata_cache[song_id] = song.get_metadata()
        
        return True
    
    def _update_title_index(self, song: Song, old_title: str, new_title: str) -> None:
        """
        Update title-based index when song title changes.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        """
        # Remove from old title
        old_key = old_title.lower().strip()
        if old_key in self.title_to_songs:
            self.title_to_songs[old_key].discard(song)
            if not self.title_to_songs[old_key]:
                del self.title_to_songs[old_key]
        
        # Add to new title
        new_key = new_title.lower().strip()
        if new_key not in self.title_to_songs:
            self.title_to_songs[new_key] = set()
        self.title_to_songs[new_key].add(song)
    
    def search_songs_by_partial_title(self, partial_title: str) -> List[Song]:
        """
        Search songs by partial title match.
        
        Time Complexity: O(n) where n is number of unique titles
        Space Complexity: O(k) where k is number of matching songs
        
        Args:
            partial_title: Partial title to search for
            
        Returns:
            List of songs with titles containing the partial match
        """
        self.lookup_count += 1
        partial_key = partial_title.lower().strip()
        matches = []
        
        for title_key, songs in self.title_to_songs.items():
            if partial_key in title_key:
                matches.extend(songs)
        
        return matches
    
    def search_songs_by_artist(self, artist: str) -> List[Song]:
        """
        Search songs by artist name.
        
        Time Complexity: O(n) where n is total number of songs
        Space Complexity: O(k) where k is number of matching songs
        
        Args:
            artist: Artist name to search for
            
        Returns:
            List of songs by the artist
        """
        self.lookup_count += 1
        artist_key = artist.lower().strip()
        matches = []
        
        for song in self.id_to_song.values():
            if artist_key in song.artist.lower():
                matches.append(song)
        
        return matches
    
    def get_all_songs(self) -> List[Song]:
        """
        Get all songs in the lookup system.
        
        Time Complexity: O(n) where n is number of songs
        Space Complexity: O(n)
        
        Returns:
            List of all songs
        """
        return list(self.id_to_song.values())
    
    def sync_with_playlist(self, playlist_songs: List[Song]) -> Dict[str, int]:
        """
        Synchronize lookup system with playlist songs.
        
        Time Complexity: O(n + m) where n is playlist size, m is current lookup size
        Space Complexity: O(n)
        
        Args:
            playlist_songs: List of songs from playlist
            
        Returns:
            Dictionary with sync statistics
        """
        playlist_ids = {song.song_id for song in playlist_songs}
        current_ids = set(self.id_to_song.keys())
        
        # Songs to add (in playlist but not in lookup)
        to_add = [song for song in playlist_songs if song.song_id not in current_ids]
        
        # Songs to remove (in lookup but not in playlist)
        to_remove = current_ids - playlist_ids
        
        # Add missing songs
        added_count = 0
        for song in to_add:
            if self.add_song(song):
                added_count += 1
        
        # Remove extra songs
        removed_count = 0
        for song_id in to_remove:
            if self.remove_song(song_id):
                removed_count += 1
        
        return {
            'added': added_count,
            'removed': removed_count,
            'total': len(self.id_to_song)
        }
    
    def clear_cache(self) -> None:
        """
        Clear metadata cache.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.metadata_cache.clear()
        self.cache_hits = 0
    
    def get_statistics(self) -> dict:
        """
        Get lookup system statistics.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Returns:
            Dictionary with system statistics
        """
        cache_hit_rate = (self.cache_hits / self.lookup_count) if self.lookup_count > 0 else 0
        
        return {
            'total_songs': len(self.id_to_song),
            'unique_titles': len(self.title_to_songs),
            'cache_size': len(self.metadata_cache),
            'total_lookups': self.lookup_count,
            'cache_hits': self.cache_hits,
            'cache_hit_rate': cache_hit_rate
        }
    
    def is_empty(self) -> bool:
        """
        Check if lookup system is empty.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.id_to_song) == 0
    
    def size(self) -> int:
        """
        Get number of songs in lookup system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.id_to_song)
    
    def clear(self) -> None:
        """
        Clear all data from lookup system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.id_to_song.clear()
        self.title_to_songs.clear()
        self.metadata_cache.clear()
        self.lookup_count = 0
        self.cache_hits = 0
    
    def __len__(self) -> int:
        """
        Get size of lookup system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.id_to_song)
    
    def __contains__(self, song_id: str) -> bool:
        """
        Check if song ID exists in lookup system.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        """
        return song_id in self.id_to_song
    
    def __str__(self) -> str:
        """
        String representation of lookup system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        stats = self.get_statistics()
        return f"Song Lookup System: {stats['total_songs']} songs, {stats['unique_titles']} unique titles, {stats['cache_hit_rate']:.2%} cache hit rate"
