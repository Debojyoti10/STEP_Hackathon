"""
Artist Blocklist System for PlayWise Music Engine
===============================================

This module implements an artist blocklist feature that allows users to permanently
avoid songs by certain artists across all playlists. The system uses a HashSet
for O(1) membership checking and provides comprehensive artist filtering capabilities.

Data Structure Used: HashSet (implemented using Python set)
Time Complexity: O(1) for add, remove, and membership checking operations
Space Complexity: O(n) where n is the number of blocked artists

Features:
- Add/remove artists from blocklist
- Check if artist is blocked (O(1) lookup)
- Case-insensitive artist matching
- Bulk operations for managing multiple artists
- Statistics and reporting functionality
- Integration with playlist and playback systems
"""

from typing import Set, List, Optional, Dict, Any
from datetime import datetime
import re

class ArtistBlocklist:
    """
    Artist Blocklist implementation using HashSet for efficient artist filtering.
    
    This class provides O(1) artist blocking/unblocking and checking operations,
    ensuring that blocked artists' songs are automatically filtered from playlists
    and playback operations.
    
    Time Complexity Analysis:
    - add_artist: O(1) - HashSet insertion
    - remove_artist: O(1) - HashSet deletion  
    - is_blocked: O(1) - HashSet membership check
    - add_multiple_artists: O(k) where k is number of artists
    - get_blocked_artists: O(n) where n is number of blocked artists
    
    Space Complexity: O(n) where n is the number of unique blocked artists
    """
    
    def __init__(self):
        """
        Initialize the artist blocklist system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        # Core HashSet for O(1) operations - stores normalized artist names
        self._blocked_artists: Set[str] = set()
        
        # Metadata tracking
        self._original_names: Dict[str, str] = {}  # normalized -> original mapping
        self._block_timestamps: Dict[str, datetime] = {}  # when each artist was blocked
        self._block_reasons: Dict[str, str] = {}  # optional reasons for blocking
        
        # Statistics
        self._total_blocks: int = 0
        self._total_unblocks: int = 0
        self._songs_filtered: int = 0  # Count of songs filtered due to blocklist
        
    def _normalize_artist_name(self, artist_name: str) -> str:
        """
        Normalize artist name for consistent matching.
        
        Handles case-insensitive matching and removes extra whitespace.
        
        Args:
            artist_name: Raw artist name
            
        Returns:
            Normalized artist name for HashSet storage
            
        Time Complexity: O(m) where m is length of artist name
        Space Complexity: O(m) for string operations
        """
        if not artist_name or not isinstance(artist_name, str):
            return ""
        
        # Convert to lowercase and strip whitespace
        normalized = artist_name.strip().lower()
        
        # Remove extra spaces and normalize whitespace
        normalized = re.sub(r'\s+', ' ', normalized)
        
        return normalized
    
    def add_artist(self, artist_name: str, reason: Optional[str] = None) -> bool:
        """
        Add an artist to the blocklist.
        
        Args:
            artist_name: Name of the artist to block
            reason: Optional reason for blocking
            
        Returns:
            True if artist was newly added, False if already blocked
            
        Time Complexity: O(1) - HashSet insertion
        Space Complexity: O(1) for single artist
        """
        if not artist_name:
            return False
            
        normalized_name = self._normalize_artist_name(artist_name)
        if not normalized_name:
            return False
        
        # Check if already blocked
        if normalized_name in self._blocked_artists:
            return False
        
        # Add to blocklist HashSet
        self._blocked_artists.add(normalized_name)
        
        # Store metadata
        self._original_names[normalized_name] = artist_name.strip()
        self._block_timestamps[normalized_name] = datetime.now()
        if reason:
            self._block_reasons[normalized_name] = reason
        
        # Update statistics
        self._total_blocks += 1
        
        return True
    
    def remove_artist(self, artist_name: str) -> bool:
        """
        Remove an artist from the blocklist.
        
        Args:
            artist_name: Name of the artist to unblock
            
        Returns:
            True if artist was removed, False if not in blocklist
            
        Time Complexity: O(1) - HashSet deletion
        Space Complexity: O(1)
        """
        if not artist_name:
            return False
            
        normalized_name = self._normalize_artist_name(artist_name)
        if normalized_name not in self._blocked_artists:
            return False
        
        # Remove from blocklist HashSet
        self._blocked_artists.remove(normalized_name)
        
        # Clean up metadata
        self._original_names.pop(normalized_name, None)
        self._block_timestamps.pop(normalized_name, None)
        self._block_reasons.pop(normalized_name, None)
        
        # Update statistics
        self._total_unblocks += 1
        
        return True
    
    def is_blocked(self, artist_name: str) -> bool:
        """
        Check if an artist is in the blocklist.
        
        This is the core O(1) membership check operation that will be called
        frequently during song addition and playback operations.
        
        Args:
            artist_name: Name of the artist to check
            
        Returns:
            True if artist is blocked, False otherwise
            
        Time Complexity: O(1) - HashSet membership check
        Space Complexity: O(1)
        """
        if not artist_name:
            return False
            
        normalized_name = self._normalize_artist_name(artist_name)
        return normalized_name in self._blocked_artists
    
    def add_multiple_artists(self, artist_names: List[str], reason: Optional[str] = None) -> Dict[str, bool]:
        """
        Add multiple artists to the blocklist in batch.
        
        Args:
            artist_names: List of artist names to block
            reason: Optional reason for blocking all artists
            
        Returns:
            Dictionary mapping artist names to success status
            
        Time Complexity: O(k) where k is number of artists
        Space Complexity: O(k) for result dictionary
        """
        results = {}
        
        for artist_name in artist_names:
            success = self.add_artist(artist_name, reason)
            results[artist_name] = success
        
        return results
    
    def remove_multiple_artists(self, artist_names: List[str]) -> Dict[str, bool]:
        """
        Remove multiple artists from the blocklist in batch.
        
        Args:
            artist_names: List of artist names to unblock
            
        Returns:
            Dictionary mapping artist names to success status
            
        Time Complexity: O(k) where k is number of artists
        Space Complexity: O(k) for result dictionary
        """
        results = {}
        
        for artist_name in artist_names:
            success = self.remove_artist(artist_name)
            results[artist_name] = success
        
        return results
    
    def get_blocked_artists(self) -> List[Dict[str, Any]]:
        """
        Get list of all blocked artists with metadata.
        
        Returns:
            List of dictionaries containing artist information
            
        Time Complexity: O(n) where n is number of blocked artists
        Space Complexity: O(n) for result list
        """
        blocked_list = []
        
        for normalized_name in self._blocked_artists:
            artist_info = {
                'name': self._original_names.get(normalized_name, normalized_name),
                'normalized_name': normalized_name,
                'blocked_at': self._block_timestamps.get(normalized_name),
                'reason': self._block_reasons.get(normalized_name, 'No reason provided')
            }
            blocked_list.append(artist_info)
        
        # Sort by block timestamp (most recent first)
        blocked_list.sort(key=lambda x: x['blocked_at'] or datetime.min, reverse=True)
        
        return blocked_list
    
    def search_blocked_artists(self, query: str) -> List[Dict[str, Any]]:
        """
        Search for blocked artists by partial name match.
        
        Args:
            query: Search query for artist names
            
        Returns:
            List of matching blocked artists
            
        Time Complexity: O(n) where n is number of blocked artists
        Space Complexity: O(k) where k is number of matches
        """
        if not query:
            return self.get_blocked_artists()
        
        query_normalized = self._normalize_artist_name(query)
        matching_artists = []
        
        for normalized_name in self._blocked_artists:
            if query_normalized in normalized_name:
                artist_info = {
                    'name': self._original_names.get(normalized_name, normalized_name),
                    'normalized_name': normalized_name,
                    'blocked_at': self._block_timestamps.get(normalized_name),
                    'reason': self._block_reasons.get(normalized_name, 'No reason provided')
                }
                matching_artists.append(artist_info)
        
        return matching_artists
    
    def clear_blocklist(self) -> int:
        """
        Clear all artists from the blocklist.
        
        Returns:
            Number of artists that were removed
            
        Time Complexity: O(1) - set.clear() operation
        Space Complexity: O(1)
        """
        count = len(self._blocked_artists)
        
        # Clear all data structures
        self._blocked_artists.clear()
        self._original_names.clear()
        self._block_timestamps.clear()
        self._block_reasons.clear()
        
        # Update statistics
        self._total_unblocks += count
        
        return count
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get comprehensive statistics about the blocklist system.
        
        Returns:
            Dictionary containing various statistics
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return {
            'total_blocked_artists': len(self._blocked_artists),
            'total_blocks_performed': self._total_blocks,
            'total_unblocks_performed': self._total_unblocks,
            'songs_filtered_count': self._songs_filtered,
            'memory_usage_bytes': self._estimate_memory_usage(),
            'blocklist_effectiveness': self._calculate_effectiveness()
        }
    
    def increment_filtered_count(self) -> None:
        """
        Increment the count of songs filtered due to blocklist.
        
        This method is called internally when songs are filtered.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._songs_filtered += 1
    
    def _estimate_memory_usage(self) -> int:
        """
        Estimate memory usage of the blocklist system.
        
        Returns:
            Estimated memory usage in bytes
            
        Time Complexity: O(n) where n is number of blocked artists
        Space Complexity: O(1)
        """
        # Rough estimation of memory usage
        memory_usage = 0
        
        # HashSet overhead
        memory_usage += len(self._blocked_artists) * 64  # Estimated per-entry overhead
        
        # String storage
        for name in self._blocked_artists:
            memory_usage += len(name) * 4  # Estimated string overhead
        
        # Metadata dictionaries
        memory_usage += len(self._original_names) * 128
        memory_usage += len(self._block_timestamps) * 64
        memory_usage += len(self._block_reasons) * 128
        
        return memory_usage
    
    def _calculate_effectiveness(self) -> float:
        """
        Calculate the effectiveness of the blocklist system.
        
        Returns:
            Effectiveness percentage (0.0 to 100.0)
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if self._total_blocks == 0:
            return 0.0
        
        # Simple effectiveness metric based on usage
        active_blocks = len(self._blocked_artists)
        total_operations = self._total_blocks + self._total_unblocks
        
        if total_operations == 0:
            return 0.0
        
        effectiveness = (active_blocks / self._total_blocks) * 100
        return min(effectiveness, 100.0)
    
    def export_blocklist(self) -> Dict[str, Any]:
        """
        Export the entire blocklist for backup or transfer.
        
        Returns:
            Dictionary containing all blocklist data
            
        Time Complexity: O(n) where n is number of blocked artists
        Space Complexity: O(n) for export data
        """
        return {
            'blocked_artists': list(self._blocked_artists),
            'original_names': self._original_names.copy(),
            'block_timestamps': {k: v.isoformat() for k, v in self._block_timestamps.items()},
            'block_reasons': self._block_reasons.copy(),
            'statistics': self.get_statistics(),
            'export_timestamp': datetime.now().isoformat()
        }
    
    def import_blocklist(self, blocklist_data: Dict[str, Any]) -> bool:
        """
        Import blocklist data from a previous export.
        
        Args:
            blocklist_data: Dictionary containing blocklist data
            
        Returns:
            True if import was successful, False otherwise
            
        Time Complexity: O(n) where n is number of artists to import
        Space Complexity: O(n) for imported data
        """
        try:
            # Clear existing data
            self.clear_blocklist()
            
            # Import blocked artists
            if 'blocked_artists' in blocklist_data:
                self._blocked_artists = set(blocklist_data['blocked_artists'])
            
            # Import metadata
            if 'original_names' in blocklist_data:
                self._original_names = blocklist_data['original_names'].copy()
            
            if 'block_timestamps' in blocklist_data:
                self._block_timestamps = {
                    k: datetime.fromisoformat(v) 
                    for k, v in blocklist_data['block_timestamps'].items()
                }
            
            if 'block_reasons' in blocklist_data:
                self._block_reasons = blocklist_data['block_reasons'].copy()
            
            # Update statistics
            self._total_blocks = len(self._blocked_artists)
            
            return True
            
        except Exception as e:
            # Clear data on import failure
            self.clear_blocklist()
            return False
    
    def __len__(self) -> int:
        """
        Return the number of blocked artists.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self._blocked_artists)
    
    def __contains__(self, artist_name: str) -> bool:
        """
        Support 'in' operator for checking if artist is blocked.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.is_blocked(artist_name)
    
    def __str__(self) -> str:
        """
        String representation of the blocklist.
        
        Time Complexity: O(n) where n is number of blocked artists
        Space Complexity: O(n) for string creation
        """
        if not self._blocked_artists:
            return "ArtistBlocklist: No artists blocked"
        
        artist_names = [self._original_names.get(name, name) for name in self._blocked_artists]
        return f"ArtistBlocklist: {len(artist_names)} artists blocked - {', '.join(sorted(artist_names)[:3])}{'...' if len(artist_names) > 3 else ''}"
