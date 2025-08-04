"""
PlayWise Music Playlist Management Engine
Main integration module that combines all data structures and algorithms.

This is the core engine that powers PlayWise's playlist management system,
integrating linked lists, stacks, trees, hashmaps, and sorting algorithms
for optimal music management and user experience.

Architecture Overview:
- Playlist Engine: Doubly linked lists for playlist management
- Playback History: Stack for undo functionality  
- Song Rating Tree: BST for rating-based organization
- Song Lookup: HashMap for O(1) song retrieval
- Playlist Sorter: Multiple sorting algorithms
- System Snapshot: Real-time analytics and dashboard

Author: PlayWise Development Team
Date: August 2025
"""

from typing import List, Optional, Dict, Any, Tuple
from datetime import datetime
import uuid

from song import Song
from playlist_engine import Playlist
from playback_history import PlaybackHistory
from song_rating_tree import SongRatingTree
from song_lookup import SongLookup
from playlist_sorter import PlaylistSorter, SortCriteria, SortOrder
from system_snapshot import SystemSnapshot
from artist_blocklist import ArtistBlocklist
from duration_visualizer import PlayDurationVisualizer

class PlayWiseEngine:
    """
    Main engine for the PlayWise music playlist management system.
    
    Integrates all data structures and algorithms to provide a comprehensive
    music management platform with real-time analytics and optimization.
    
    Key Features:
    - Multi-playlist management with linked lists
    - Playback history with undo functionality (stack)
    - Rating-based song organization (BST)
    - Instant song lookup (HashMap)
    - Advanced sorting algorithms
    - Real-time system analytics
    """
    
    def __init__(self, engine_name: str = "PlayWise Engine"):
        """
        Initialize the PlayWise engine with all components.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            engine_name: Name identifier for this engine instance
        """
        self.engine_name = engine_name
        self.created_at = datetime.now()
        
        # Core Components
        self.playlists: Dict[str, Playlist] = {}  # playlist_id -> Playlist
        self.current_playlist_id: Optional[str] = None
        
        # Data Structure Components
        self.playback_history = PlaybackHistory(max_history=100)
        self.rating_tree = SongRatingTree()
        self.song_lookup = SongLookup()
        self.sorter = PlaylistSorter()
        self.system_snapshot = SystemSnapshot()
        
        # Specialized Components (New Features)
        self.artist_blocklist = ArtistBlocklist()
        self.duration_visualizer = PlayDurationVisualizer()
        
        # Register components with snapshot system
        self.system_snapshot.register_components(
            self.playback_history,
            self.rating_tree,
            self.song_lookup,
            self.sorter
        )
        
        # Engine Statistics
        self.total_operations = 0
        self.performance_log: List[Dict[str, Any]] = []
        
        print(f"✅ {self.engine_name} initialized successfully!")
        print(f"📊 All data structures and algorithms are ready.")
    
    # =================================================================
    # PLAYLIST MANAGEMENT (Doubly Linked Lists)
    # =================================================================
    
    def create_playlist(self, name: str) -> str:
        """
        Create a new playlist using doubly linked list.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            name: Name for the new playlist
            
        Returns:
            Unique playlist ID
        """
        playlist_id = str(uuid.uuid4())
        playlist = Playlist(name)
        
        self.playlists[playlist_id] = playlist
        self.system_snapshot.add_playlist(playlist)
        
        # Set as current if it's the first playlist
        if self.current_playlist_id is None:
            self.current_playlist_id = playlist_id
        
        self._log_operation("create_playlist", {"playlist_id": playlist_id, "name": name})
        
        print(f"📝 Created playlist '{name}' with ID: {playlist_id}")
        return playlist_id
    
    def add_song_to_playlist(self, playlist_id: str, title: str, artist: str, 
                           duration: int, position: Optional[int] = None) -> Optional[str]:
        """
        Add song to specified playlist with artist blocklist checking.
        
        Time Complexity: O(n) where n is position (O(1) for append)
        Space Complexity: O(1)
        
        Args:
            playlist_id: Target playlist ID
            title: Song title
            artist: Artist name
            duration: Duration in seconds
            position: Optional position to insert at
            
        Returns:
            Song ID if successful, None otherwise
        """
        if playlist_id not in self.playlists:
            print(f"❌ Playlist {playlist_id} not found")
            return None
        
        # Check artist blocklist (O(1) HashSet lookup)
        if self.artist_blocklist.is_blocked(artist):
            print(f"🚫 Artist '{artist}' is blocked. Song '{title}' not added.")
            self.artist_blocklist.increment_filtered_count()
            return None
        
        # Create new song
        song_id = str(uuid.uuid4())
        song = Song(song_id, title, artist, duration)
        
        # Add to playlist
        playlist = self.playlists[playlist_id]
        success = playlist.add_song(song, position)
        
        if success:
            # Add to lookup system
            if self.song_lookup.add_song(song):
                # Add to duration visualizer (O(log n) heap operations)
                self.duration_visualizer.add_song(song)
                
                self._log_operation("add_song", {
                    "playlist_id": playlist_id, 
                    "song_id": song_id, 
                    "title": title,
                    "position": position
                })
                
                print(f"🎵 Added '{title}' by {artist} to playlist '{playlist.name}'")
                return song_id
            else:
                print(f"⚠️ Warning: Song '{title}' added to playlist but failed to index in lookup system")
                return song_id
        
        return None
    
    def remove_song_from_playlist(self, playlist_id: str, index: int) -> bool:
        """
        Remove song from playlist at specified index.
        
        Time Complexity: O(n) where n is the index
        Space Complexity: O(1)
        
        Args:
            playlist_id: Source playlist ID
            index: Index of song to remove
            
        Returns:
            True if successful
        """
        if playlist_id not in self.playlists:
            return False
        
        playlist = self.playlists[playlist_id]
        removed_song = playlist.delete_song(index)
        
        if removed_song:
            # Remove from lookup system
            self.song_lookup.remove_song(removed_song.song_id)
            
            # Remove from rating tree
            self.rating_tree.delete_song(removed_song.song_id)
            
            # Remove from duration visualizer (O(log n) with lazy deletion)
            self.duration_visualizer.remove_song(removed_song.song_id)
            
            self._log_operation("remove_song", {
                "playlist_id": playlist_id,
                "index": index,
                "song_id": removed_song.song_id
            })
            
            print(f"🗑️ Removed '{removed_song.title}' from playlist")
            return True
        
        return False
    
    def move_song_in_playlist(self, playlist_id: str, from_index: int, to_index: int) -> bool:
        """
        Move song from one position to another in playlist.
        
        Time Complexity: O(n) where n is max(from_index, to_index)
        Space Complexity: O(1)
        
        Args:
            playlist_id: Target playlist ID
            from_index: Current position
            to_index: Target position
            
        Returns:
            True if successful
        """
        if playlist_id not in self.playlists:
            return False
        
        playlist = self.playlists[playlist_id]
        success = playlist.move_song(from_index, to_index)
        
        if success:
            self._log_operation("move_song", {
                "playlist_id": playlist_id,
                "from_index": from_index,
                "to_index": to_index
            })
            
            print(f"↔️ Moved song from position {from_index} to {to_index}")
        
        return success
    
    def reverse_playlist(self, playlist_id: str) -> bool:
        """
        Reverse entire playlist order.
        
        Time Complexity: O(n) where n is number of songs
        Space Complexity: O(1)
        
        Args:
            playlist_id: Playlist to reverse
            
        Returns:
            True if successful
        """
        if playlist_id not in self.playlists:
            return False
        
        playlist = self.playlists[playlist_id]
        success = playlist.reverse_playlist()
        
        if success:
            self._log_operation("reverse_playlist", {"playlist_id": playlist_id})
            print(f"🔄 Reversed playlist '{playlist.name}'")
        
        return success
    
    # =================================================================
    # PLAYBACK HISTORY MANAGEMENT (Stack)
    # =================================================================
    
    def play_song(self, playlist_id: str, index: int) -> bool:
        """
        Play song and add to history stack with artist blocklist checking.
        
        Time Complexity: O(n) for playlist lookup + O(1) for history
        Space Complexity: O(1)
        
        Args:
            playlist_id: Playlist containing the song
            index: Index of song to play
            
        Returns:
            True if song was played successfully
        """
        if playlist_id not in self.playlists:
            return False
        
        playlist = self.playlists[playlist_id]
        song = playlist.get_song_at_index(index)
        
        if song:
            # Check artist blocklist before playing (O(1) HashSet lookup)
            if self.artist_blocklist.is_blocked(song.artist):
                print(f"🚫 Cannot play '{song.title}' - Artist '{song.artist}' is blocked")
                self.artist_blocklist.increment_filtered_count()
                return False
            
            # Mark as played and add to history
            self.playback_history.add_played_song(song)
            
            self._log_operation("play_song", {
                "playlist_id": playlist_id,
                "song_id": song.song_id,
                "title": song.title
            })
            
            print(f"▶️ Now playing: '{song.title}' by {song.artist}")
            return True
        
        return False
    
    def undo_last_play(self) -> Optional[Song]:
        """
        Undo last played song (remove from history).
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Returns:
            Song that was undone, or None if history empty
        """
        undone_song = self.playback_history.undo_last_play()
        
        if undone_song:
            self._log_operation("undo_play", {"song_id": undone_song.song_id})
            print(f"⏪ Undid play of '{undone_song.title}'")
        
        return undone_song
    
    def get_recent_plays(self, count: int = 10) -> List[Song]:
        """
        Get recently played songs.
        
        Time Complexity: O(min(count, history_size))
        Space Complexity: O(min(count, history_size))
        
        Args:
            count: Number of recent songs to return
            
        Returns:
            List of recently played songs
        """
        return self.playback_history.get_recent_history(count)
    
    # =================================================================
    # SONG RATING MANAGEMENT (Binary Search Tree)
    # =================================================================
    
    def rate_song(self, song_id: str, rating: int) -> bool:
        """
        Rate a song and add to rating tree.
        
        Time Complexity: O(log n) average case for BST insertion
        Space Complexity: O(1)
        
        Args:
            song_id: ID of song to rate
            rating: Rating (1-5 stars)
            
        Returns:
            True if rating was successful
        """
        song = self.song_lookup.get_song_by_id(song_id)
        if not song:
            print(f"❌ Song {song_id} not found")
            return False
        
        if not 1 <= rating <= 5:
            print(f"❌ Rating must be between 1 and 5")
            return False
        
        # Update song rating
        old_rating = song.rating
        song.set_rating(rating)
        
        # Add to rating tree
        success = self.rating_tree.insert_song(song, rating)
        
        if success:
            # Update metadata cache
            self.song_lookup.update_song_metadata(song_id, rating=rating)
            
            self._log_operation("rate_song", {
                "song_id": song_id,
                "old_rating": old_rating,
                "new_rating": rating
            })
            
            print(f"⭐ Rated '{song.title}' with {rating} stars")
        
        return success
    
    def get_songs_by_rating(self, rating: int) -> List[Song]:
        """
        Get all songs with specific rating.
        
        Time Complexity: O(log n) average case
        Space Complexity: O(k) where k is number of songs with that rating
        
        Args:
            rating: Rating to search for (1-5)
            
        Returns:
            List of songs with the rating
        """
        return self.rating_tree.search_by_rating(rating)
    
    def get_top_rated_songs(self, count: int = 10) -> List[Song]:
        """
        Get top-rated songs.
        
        Time Complexity: O(n) where n is total songs in tree
        Space Complexity: O(min(count, n))
        
        Args:
            count: Maximum number of songs to return
            
        Returns:
            List of top-rated songs
        """
        return self.rating_tree.get_top_rated_songs(count)
    
    # =================================================================
    # SONG LOOKUP (HashMap)
    # =================================================================
    
    def search_song_by_id(self, song_id: str) -> Optional[Song]:
        """
        Search song by ID using HashMap.
        
        Time Complexity: O(1) average case
        Space Complexity: O(1)
        
        Args:
            song_id: Song ID to search for
            
        Returns:
            Song object or None if not found
        """
        return self.song_lookup.get_song_by_id(song_id)
    
    def search_songs_by_title(self, title: str) -> List[Song]:
        """
        Search songs by exact title.
        
        Time Complexity: O(1) average case
        Space Complexity: O(k) where k is number of songs with that title
        
        Args:
            title: Title to search for
            
        Returns:
            List of songs with matching title
        """
        return self.song_lookup.get_songs_by_title(title)
    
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
        return self.song_lookup.search_songs_by_partial_title(partial_title)
    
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
        return self.song_lookup.search_songs_by_artist(artist)
    
    # =================================================================
    # PLAYLIST SORTING (Multiple Algorithms)
    # =================================================================
    
    def sort_playlist(self, playlist_id: str, criteria: SortCriteria, 
                     order: SortOrder = SortOrder.ASCENDING, 
                     algorithm: str = "merge") -> bool:
        """
        Sort playlist using specified algorithm and criteria.
        
        Time Complexity: Depends on algorithm (generally O(n log n))
        Space Complexity: Depends on algorithm
        
        Args:
            playlist_id: Playlist to sort
            criteria: Sorting criteria
            order: Sort order (ascending/descending)
            algorithm: Algorithm to use ("merge", "quick", "heap", "hybrid")
            
        Returns:
            True if sorting was successful
        """
        if playlist_id not in self.playlists:
            return False
        
        playlist = self.playlists[playlist_id]
        songs = playlist.get_songs()
        
        if not songs:
            return True
        
        # Choose sorting algorithm
        if algorithm.lower() == "merge":
            sorted_songs = self.sorter.merge_sort(songs, criteria, order)
        elif algorithm.lower() == "quick":
            sorted_songs = self.sorter.quick_sort(songs, criteria, order)
        elif algorithm.lower() == "heap":
            sorted_songs = self.sorter.heap_sort(songs, criteria, order)
        elif algorithm.lower() == "hybrid":
            sorted_songs = self.sorter.hybrid_sort(songs, criteria, order)
        else:
            print(f"❌ Unknown algorithm: {algorithm}")
            return False
        
        # Replace playlist contents with sorted songs
        playlist.clear()
        for song in sorted_songs:
            playlist.add_song(song)
        
        self._log_operation("sort_playlist", {
            "playlist_id": playlist_id,
            "criteria": criteria.value,
            "order": order.value,
            "algorithm": algorithm
        })
        
        print(f"🔄 Sorted playlist '{playlist.name}' by {criteria.value} ({order.value}) using {algorithm} sort")
        return True
    
    def compare_sort_algorithms(self, playlist_id: str, criteria: SortCriteria) -> Dict[str, Any]:
        """
        Compare performance of different sorting algorithms.
        
        Time Complexity: O(n log n * k) where k is number of algorithms
        Space Complexity: O(n * k)
        
        Args:
            playlist_id: Playlist to use for comparison
            criteria: Sorting criteria
            
        Returns:
            Performance comparison results
        """
        if playlist_id not in self.playlists:
            return {}
        
        playlist = self.playlists[playlist_id]
        songs = playlist.get_songs()
        
        results = self.sorter.compare_algorithms(songs, criteria)
        
        print(f"📊 Algorithm comparison completed for {len(songs)} songs")
        return results
    
    # =================================================================
    # SYSTEM ANALYTICS AND DASHBOARD
    # =================================================================
    
    def get_dashboard_data(self) -> Dict[str, Any]:
        """
        Get complete dashboard data with real-time analytics.
        
        Time Complexity: O(n) where n is total songs across all components
        Space Complexity: O(n)
        
        Returns:
            Complete dashboard data
        """
        return self.system_snapshot.export_snapshot()
    
    def get_system_statistics(self) -> Dict[str, Any]:
        """
        Get comprehensive system statistics.
        
        Time Complexity: O(1) for most metrics
        Space Complexity: O(1)
        
        Returns:
            System statistics dictionary
        """
        stats = {
            'engine_info': {
                'name': self.engine_name,
                'created_at': self.created_at,
                'uptime_seconds': (datetime.now() - self.created_at).total_seconds(),
                'total_operations': self.total_operations
            },
            'playlists': {
                'count': len(self.playlists),
                'current_playlist': self.current_playlist_id,
                'total_songs': sum(len(p.get_songs()) for p in self.playlists.values())
            },
            'lookup_system': self.song_lookup.get_statistics(),
            'playback_history': {
                'size': len(self.playback_history),
                'max_size': self.playback_history.max_history
            },
            'rating_tree': {
                'total_songs': self.rating_tree.get_total_songs(),
                'rating_distribution': self.rating_tree.get_rating_statistics()
            }
        }
        
        return stats
    
    def optimize_system(self) -> Dict[str, Any]:
        """
        Perform system optimization and cleanup.
        
        Time Complexity: O(n) where n is total songs
        Space Complexity: O(1)
        
        Returns:
            Optimization results
        """
        optimization_results = {
            'cache_cleared': False,
            'lookup_synced': False,
            'history_optimized': False,
            'performance_improved': False,
            'sync_stats': {}
        }
        
        # Clear lookup cache to free memory
        if self.song_lookup.size() > 0:
            self.song_lookup.clear_cache()
            optimization_results['cache_cleared'] = True
        
        # Sync lookup system with all playlists
        all_songs = []
        for playlist in self.playlists.values():
            all_songs.extend(playlist.get_songs())
        
        if all_songs:
            sync_results = self.song_lookup.sync_with_playlist(all_songs)
            optimization_results['lookup_synced'] = True
            optimization_results['sync_stats'] = sync_results
        
        # Optimize playback history if it's getting large
        if len(self.playback_history) > self.playback_history.max_history * 0.8:
            # History will automatically truncate on next addition
            optimization_results['history_optimized'] = True
        
        optimization_results['performance_improved'] = True
        
        self._log_operation("optimize_system", optimization_results)
        
        print("🔧 System optimization completed")
        return optimization_results
    
    # =================================================================
    # UTILITY AND HELPER METHODS
    # =================================================================
    
    def _log_operation(self, operation: str, details: Dict[str, Any]) -> None:
        """
        Log system operation for performance tracking.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.total_operations += 1
        
        log_entry = {
            'operation': operation,
            'timestamp': datetime.now(),
            'details': details,
            'operation_number': self.total_operations
        }
        
        self.performance_log.append(log_entry)
        
        # Keep only last 1000 operations
        if len(self.performance_log) > 1000:
            self.performance_log = self.performance_log[-1000:]
    
    def get_playlist_info(self, playlist_id: str) -> Optional[Dict[str, Any]]:
        """
        Get detailed information about a playlist.
        
        Time Complexity: O(n) where n is number of songs in playlist
        Space Complexity: O(n)
        
        Args:
            playlist_id: Playlist ID to get info for
            
        Returns:
            Playlist information dictionary or None if not found
        """
        if playlist_id not in self.playlists:
            return None
        
        playlist = self.playlists[playlist_id]
        songs = playlist.get_songs()
        
        total_duration = sum(song.duration for song in songs)
        rated_songs = [s for s in songs if s.rating > 0]
        avg_rating = sum(s.rating for s in rated_songs) / len(rated_songs) if rated_songs else 0
        
        return {
            'id': playlist_id,
            'name': playlist.name,
            'song_count': len(songs),
            'total_duration_seconds': total_duration,
            'total_duration_formatted': f"{total_duration // 60}:{total_duration % 60:02d}",
            'average_rating': round(avg_rating, 2),
            'unique_artists': len(set(song.artist for song in songs)),
            'is_current': playlist_id == self.current_playlist_id
        }
    
    def list_all_playlists(self) -> List[Dict[str, Any]]:
        """
        Get information about all playlists.
        
        Time Complexity: O(p * s) where p is playlists, s is avg songs per playlist
        Space Complexity: O(p)
        
        Returns:
            List of playlist information dictionaries
        """
        result = []
        for pid in self.playlists.keys():
            info = self.get_playlist_info(pid)
            if info:
                result.append(info)
        return result
    
    def set_current_playlist(self, playlist_id: str) -> bool:
        """
        Set the current active playlist.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            playlist_id: Playlist to set as current
            
        Returns:
            True if successful
        """
        if playlist_id not in self.playlists:
            return False
        
        self.current_playlist_id = playlist_id
        self._log_operation("set_current_playlist", {"playlist_id": playlist_id})
        
        print(f"📌 Set '{self.playlists[playlist_id].name}' as current playlist")
        return True
    
    # =================================================================
    # SPECIALIZED FEATURES
    # =================================================================
    
    # Artist Blocklist Management (HashSet - O(1) operations)
    
    def block_artist(self, artist_name: str, reason: Optional[str] = None) -> bool:
        """
        Add an artist to the blocklist.
        
        Time Complexity: O(1) - HashSet insertion
        Space Complexity: O(1)
        
        Args:
            artist_name: Name of artist to block
            reason: Optional reason for blocking
            
        Returns:
            True if artist was newly blocked
        """
        success = self.artist_blocklist.add_artist(artist_name, reason)
        
        if success:
            self._log_operation("block_artist", {
                "artist": artist_name,
                "reason": reason or "No reason provided"
            })
            print(f"🚫 Blocked artist: '{artist_name}'")
        else:
            print(f"⚠️ Artist '{artist_name}' is already blocked")
        
        return success
    
    def unblock_artist(self, artist_name: str) -> bool:
        """
        Remove an artist from the blocklist.
        
        Time Complexity: O(1) - HashSet deletion
        Space Complexity: O(1)
        
        Args:
            artist_name: Name of artist to unblock
            
        Returns:
            True if artist was unblocked
        """
        success = self.artist_blocklist.remove_artist(artist_name)
        
        if success:
            self._log_operation("unblock_artist", {"artist": artist_name})
            print(f"✅ Unblocked artist: '{artist_name}'")
        else:
            print(f"⚠️ Artist '{artist_name}' was not in blocklist")
        
        return success
    
    def is_artist_blocked(self, artist_name: str) -> bool:
        """
        Check if an artist is blocked.
        
        Time Complexity: O(1) - HashSet membership check
        Space Complexity: O(1)
        
        Args:
            artist_name: Name of artist to check
            
        Returns:
            True if artist is blocked
        """
        return self.artist_blocklist.is_blocked(artist_name)
    
    def get_blocked_artists(self) -> List[Dict[str, Any]]:
        """
        Get all blocked artists with metadata.
        
        Time Complexity: O(n) where n is number of blocked artists
        Space Complexity: O(n)
        
        Returns:
            List of blocked artist information
        """
        return self.artist_blocklist.get_blocked_artists()
    
    def block_multiple_artists(self, artist_names: List[str], reason: Optional[str] = None) -> Dict[str, bool]:
        """
        Block multiple artists in batch.
        
        Time Complexity: O(k) where k is number of artists
        Space Complexity: O(k)
        
        Args:
            artist_names: List of artist names to block
            reason: Optional reason for blocking
            
        Returns:
            Dictionary mapping artist names to success status
        """
        results = self.artist_blocklist.add_multiple_artists(artist_names, reason)
        
        successful_blocks = [name for name, success in results.items() if success]
        if successful_blocks:
            self._log_operation("block_multiple_artists", {
                "artists": successful_blocks,
                "reason": reason or "No reason provided"
            })
            print(f"🚫 Blocked {len(successful_blocks)} artists")
        
        return results
    
    def get_blocklist_statistics(self) -> Dict[str, Any]:
        """
        Get comprehensive blocklist statistics.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Returns:
            Dictionary containing blocklist statistics
        """
        return self.artist_blocklist.get_statistics()
    
    # Duration Visualization (Min/Max Heaps + Aggregation)
    
    def get_playlist_duration_summary(self, playlist_id: str) -> Optional[Dict[str, Any]]:
        """
        Get duration summary for a specific playlist.
        
        Time Complexity: O(n) where n is songs in playlist
        Space Complexity: O(n) for temporary visualizer
        
        Args:
            playlist_id: Playlist to analyze
            
        Returns:
            Dictionary containing duration analytics
        """
        if playlist_id not in self.playlists:
            return None
        
        # Create temporary visualizer for this playlist
        temp_visualizer = PlayDurationVisualizer()
        
        # Add all songs from playlist
        playlist = self.playlists[playlist_id]
        for song in playlist.get_songs():
            temp_visualizer.add_song(song)
        
        # Generate comprehensive summary
        stats = temp_visualizer.calculate_statistics()
        
        # Get shortest and longest songs
        shortest_song = temp_visualizer.get_shortest_song()
        longest_song = temp_visualizer.get_longest_song()
        
        return {
            'playlist_name': playlist.name,
            'total_duration': stats.total_duration,
            'total_duration_formatted': temp_visualizer.get_total_duration_formatted(),
            'song_count': stats.song_count,
            'average_duration': stats.average_duration,
            'shortest_song': shortest_song.get_metadata() if shortest_song else None,
            'longest_song': longest_song.get_metadata() if longest_song else None,
            'median_duration': stats.median_duration,
            'standard_deviation': stats.standard_deviation,
            'duration_distribution': temp_visualizer.get_duration_distribution()
        }
    
    def get_global_duration_summary(self) -> Dict[str, Any]:
        """
        Get duration summary for all songs across all playlists.
        
        Time Complexity: O(1) - uses global visualizer
        Space Complexity: O(1)
        
        Returns:
            Dictionary containing global duration analytics
        """
        stats = self.duration_visualizer.calculate_statistics()
        
        # Get shortest and longest songs
        shortest_song = self.duration_visualizer.get_shortest_song()
        longest_song = self.duration_visualizer.get_longest_song()
        
        return {
            'total_duration': stats.total_duration,
            'total_duration_formatted': self.duration_visualizer.get_total_duration_formatted(),
            'song_count': stats.song_count,
            'average_duration': stats.average_duration,
            'shortest_song': shortest_song.get_metadata() if shortest_song else None,
            'longest_song': longest_song.get_metadata() if longest_song else None,
            'median_duration': stats.median_duration,
            'standard_deviation': stats.standard_deviation,
            'top_shortest_songs': [song.get_metadata() for song in self.duration_visualizer.get_top_shortest_songs(5)],
            'top_longest_songs': [song.get_metadata() for song in self.duration_visualizer.get_top_longest_songs(5)],
            'duration_distribution': self.duration_visualizer.get_duration_distribution(),
            'performance_metrics': self.duration_visualizer.get_performance_metrics()
        }
    
    def get_playlist_duration_comparison(self) -> List[Dict[str, Any]]:
        """
        Compare duration statistics across all playlists.
        
        Time Complexity: O(n*m) where n is playlists, m is average songs per playlist
        Space Complexity: O(n*m) for analysis
        
        Returns:
            List of playlist duration comparisons
        """
        comparison_data = []
        
        for playlist_id in self.playlists:
            summary = self.get_playlist_duration_summary(playlist_id)
            if summary:
                comparison_data.append(summary)
        
        # Sort by total duration (longest first)
        comparison_data.sort(key=lambda x: x['total_duration'], reverse=True)
        
        return comparison_data
    
    def find_songs_by_duration_range(self, min_duration: int, max_duration: int) -> List[Dict[str, Any]]:
        """
        Find all songs within a specific duration range.
        
        Time Complexity: O(n) where n is total songs
        Space Complexity: O(k) where k is matching songs
        
        Args:
            min_duration: Minimum duration in seconds
            max_duration: Maximum duration in seconds
            
        Returns:
            List of songs within the duration range
        """
        matching_songs = []
        
        for playlist in self.playlists.values():
            for song in playlist.get_songs():
                if min_duration <= song.duration <= max_duration:
                    matching_songs.append({
                        'song': song.get_metadata(),
                        'playlist': playlist.name,
                        'duration': song.duration
                    })
        
        # Sort by duration
        matching_songs.sort(key=lambda x: x['duration'])
        
        return matching_songs
    
    def optimize_duration_tracking(self) -> Dict[str, Any]:
        """
        Optimize the duration visualizer performance.
        
        Time Complexity: O(n log n) for heap cleanup
        Space Complexity: O(n)
        
        Returns:
            Optimization results
        """
        return self.duration_visualizer.optimize_performance()
    
    def export_specialized_analytics(self) -> Dict[str, Any]:
        """
        Export comprehensive analytics from specialized features.
        
        Time Complexity: O(n log n) for sorting operations
        Space Complexity: O(n) for export data
        
        Returns:
            Complete analytics export including blocklist and duration data
        """
        return {
            'blocklist_analytics': {
                'statistics': self.get_blocklist_statistics(),
                'blocked_artists': self.get_blocked_artists(),
                'total_blocked': len(self.artist_blocklist)
            },
            'duration_analytics': {
                'global_summary': self.get_global_duration_summary(),
                'playlist_comparisons': self.get_playlist_duration_comparison(),
                'visualization_data': self.duration_visualizer.export_visualization_data()
            },
            'system_integration': {
                'total_playlists': len(self.playlists),
                'total_operations': self.total_operations,
                'engine_uptime': (datetime.now() - self.created_at).total_seconds(),
                'specialized_features_active': True
            },
            'export_timestamp': datetime.now().isoformat()
        }
    
    def __str__(self) -> str:
        """
        String representation of the PlayWise engine.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return (f"{self.engine_name}: "
                f"{len(self.playlists)} playlists, "
                f"{self.total_operations} operations, "
                f"{self.song_lookup.size()} songs indexed")
    
    def __repr__(self) -> str:
        """
        Detailed representation for debugging.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return (f"PlayWiseEngine(name='{self.engine_name}', "
                f"playlists={len(self.playlists)}, "
                f"operations={self.total_operations}, "
                f"created='{self.created_at}')")
