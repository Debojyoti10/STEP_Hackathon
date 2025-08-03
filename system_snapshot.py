"""
System Snapshot Module (Live Dashboard Prototype)
Provides real-time analytics and statistics for the PlayWise music system.

Key Features:
- Real-time system statistics and analytics
- Top songs analysis by various criteria
- Rating distribution and trends
- Performance monitoring and optimization insights
- Export functionality for dashboard data
"""

from typing import Dict, List, Optional, Tuple, Any
from datetime import datetime, timedelta
from dataclasses import dataclass
from song import Song
from playlist_engine import Playlist
from playback_history import PlaybackHistory
from song_rating_tree import SongRatingTree
from song_lookup import SongLookup
from playlist_sorter import PlaylistSorter, SortCriteria, SortOrder

@dataclass
class SystemStats:
    """Data class for system statistics."""
    total_songs: int
    total_playlists: int
    total_plays: int
    unique_artists: int
    avg_song_duration: float
    avg_rating: float
    cache_hit_rate: float
    timestamp: datetime

class SystemSnapshot:
    """
    Real-time analytics and dashboard system for PlayWise.
    
    Integrates with all system components to provide comprehensive
    insights and statistics about music library and user behavior.
    """
    
    def __init__(self):
        """
        Initialize system snapshot module.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.playlists: List[Playlist] = []
        self.history: Optional[PlaybackHistory] = None
        self.rating_tree: Optional[SongRatingTree] = None
        self.lookup: Optional[SongLookup] = None
        self.sorter: Optional[PlaylistSorter] = None
        
        # Analytics data
        self.analytics_history: List[SystemStats] = []
        self.last_snapshot_time: Optional[datetime] = None
    
    def register_components(self, history: PlaybackHistory, rating_tree: SongRatingTree,
                          lookup: SongLookup, sorter: PlaylistSorter) -> None:
        """
        Register system components for analytics.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            history: Playback history component
            rating_tree: Song rating tree component
            lookup: Song lookup component
            sorter: Playlist sorter component
        """
        self.history = history
        self.rating_tree = rating_tree
        self.lookup = lookup
        self.sorter = sorter
    
    def add_playlist(self, playlist: Playlist) -> None:
        """
        Add playlist to be monitored.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if playlist not in self.playlists:
            self.playlists.append(playlist)
    
    def remove_playlist(self, playlist: Playlist) -> bool:
        """
        Remove playlist from monitoring.
        
        Time Complexity: O(n) where n is number of playlists
        Space Complexity: O(1)
        """
        try:
            self.playlists.remove(playlist)
            return True
        except ValueError:
            return False
    
    def get_top_longest_songs(self, count: int = 5) -> List[Tuple[Song, int]]:
        """
        Get top longest songs across all playlists.
        
        Time Complexity: O(n log k) where n is total songs, k is count
        Space Complexity: O(n)
        
        Args:
            count: Number of top songs to return
            
        Returns:
            List of (song, duration) tuples sorted by duration desc
        """
        all_songs = self._get_all_unique_songs()
        
        if not all_songs:
            return []
        
        # Sort by duration (descending) and take top count
        sorted_songs = sorted(all_songs, key=lambda s: s.duration, reverse=True)
        return [(song, song.duration) for song in sorted_songs[:count]]
    
    def get_most_recently_played_songs(self, count: int = 5) -> List[Tuple[Song, datetime]]:
        """
        Get most recently played songs.
        
        Time Complexity: O(h) where h is history size
        Space Complexity: O(min(count, h))
        
        Args:
            count: Number of recent songs to return
            
        Returns:
            List of (song, last_played) tuples
        """
        if not self.history:
            return []
        
        recent_songs = self.history.get_recent_history(count)
        return [(song, song.last_played or datetime.min) for song in recent_songs]
    
    def get_song_count_by_rating(self) -> Dict[int, int]:
        """
        Get count of songs for each rating (1-5 stars).
        
        Time Complexity: O(n) where n is number of nodes in rating tree
        Space Complexity: O(1) - fixed size output
        
        Returns:
            Dictionary mapping rating to song count
        """
        if not self.rating_tree:
            # Fallback: count from all songs
            all_songs = self._get_all_unique_songs()
            rating_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
            
            for song in all_songs:
                if 1 <= song.rating <= 5:
                    rating_counts[song.rating] += 1
            
            return rating_counts
        
        return self.rating_tree.get_rating_statistics()
    
    def get_top_rated_songs(self, count: int = 10) -> List[Song]:
        """
        Get top-rated songs (5-star first, then 4-star, etc.).
        
        Time Complexity: O(n) where n is total songs in rating tree
        Space Complexity: O(k) where k is min(count, total_songs)
        
        Args:
            count: Maximum number of songs to return
            
        Returns:
            List of top-rated songs
        """
        if not self.rating_tree:
            # Fallback: sort all songs by rating
            all_songs = self._get_all_unique_songs()
            sorted_songs = sorted(all_songs, key=lambda s: (s.rating, s.title), reverse=True)
            return sorted_songs[:count]
        
        return self.rating_tree.get_top_rated_songs(count)
    
    def get_artist_statistics(self) -> Dict[str, Dict[str, Any]]:
        """
        Get comprehensive statistics by artist.
        
        Time Complexity: O(n) where n is total songs
        Space Complexity: O(k) where k is number of unique artists
        
        Returns:
            Dictionary with artist statistics
        """
        all_songs = self._get_all_unique_songs()
        artist_stats = {}
        
        for song in all_songs:
            artist = song.artist
            if artist not in artist_stats:
                artist_stats[artist] = {
                    'song_count': 0,
                    'total_duration': 0,
                    'avg_rating': 0,
                    'songs': [],
                    'play_count': 0
                }
            
            stats = artist_stats[artist]
            stats['song_count'] += 1
            stats['total_duration'] += song.duration
            stats['songs'].append(song)
            
            # Count plays from history
            if self.history:
                stats['play_count'] += self.history.get_all_history().count(song)
        
        # Calculate averages
        for artist, stats in artist_stats.items():
            if stats['song_count'] > 0:
                stats['avg_duration'] = stats['total_duration'] / stats['song_count']
                
                # Calculate average rating (only for rated songs)
                rated_songs = [s for s in stats['songs'] if s.rating > 0]
                if rated_songs:
                    stats['avg_rating'] = sum(s.rating for s in rated_songs) / len(rated_songs)
                else:
                    stats['avg_rating'] = 0
            
            # Remove songs list from output (too large)
            del stats['songs']
        
        return artist_stats
    
    def get_playlist_analytics(self) -> Dict[str, Any]:
        """
        Get analytics for all monitored playlists.
        
        Time Complexity: O(p * s) where p is playlists, s is avg songs per playlist
        Space Complexity: O(p)
        
        Returns:
            Dictionary with playlist analytics
        """
        analytics = {
            'total_playlists': len(self.playlists),
            'playlists': []
        }
        
        total_songs = 0
        total_duration = 0
        
        for playlist in self.playlists:
            playlist_songs = playlist.get_songs()
            playlist_duration = sum(song.duration for song in playlist_songs)
            playlist_avg_rating = 0
            
            if playlist_songs:
                rated_songs = [s for s in playlist_songs if s.rating > 0]
                if rated_songs:
                    playlist_avg_rating = sum(s.rating for s in rated_songs) / len(rated_songs)
            
            playlist_info = {
                'name': playlist.name,
                'song_count': len(playlist_songs),
                'total_duration': playlist_duration,
                'avg_duration': playlist_duration / len(playlist_songs) if playlist_songs else 0,
                'avg_rating': playlist_avg_rating,
                'unique_artists': len(set(song.artist for song in playlist_songs))
            }
            
            analytics['playlists'].append(playlist_info)
            total_songs += len(playlist_songs)
            total_duration += playlist_duration
        
        analytics.update({
            'total_songs_across_playlists': total_songs,
            'total_duration_across_playlists': total_duration,
            'avg_songs_per_playlist': total_songs / len(self.playlists) if self.playlists else 0,
            'avg_duration_per_playlist': total_duration / len(self.playlists) if self.playlists else 0
        })
        
        return analytics
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """
        Get system performance metrics.
        
        Time Complexity: O(1) for cached metrics
        Space Complexity: O(1)
        
        Returns:
            Dictionary with performance metrics
        """
        metrics = {}
        
        # Lookup system metrics
        if self.lookup:
            lookup_stats = self.lookup.get_statistics()
            metrics['lookup'] = lookup_stats
        
        # Playback history metrics
        if self.history:
            history_stats = self.history.get_statistics()
            metrics['history'] = {
                'size': len(self.history),
                'total_plays': history_stats['total_plays'],
                'unique_songs': history_stats['unique_songs']
            }
        
        # Rating tree metrics
        if self.rating_tree:
            metrics['rating_tree'] = {
                'total_songs': self.rating_tree.get_total_songs(),
                'is_empty': self.rating_tree.is_empty()
            }
        
        # Sorting performance
        if self.sorter:
            recent_sorts = self.sorter.get_sort_history()[-10:]  # Last 10 sorts
            if recent_sorts:
                avg_comparisons = sum(s['comparisons'] for s in recent_sorts) / len(recent_sorts)
                avg_swaps = sum(s['swaps'] for s in recent_sorts) / len(recent_sorts)
                
                metrics['sorting'] = {
                    'recent_operations': len(recent_sorts),
                    'avg_comparisons': avg_comparisons,
                    'avg_swaps': avg_swaps
                }
        
        return metrics
    
    def get_trending_data(self, days: int = 7) -> Dict[str, Any]:
        """
        Get trending data for the past specified days.
        
        Time Complexity: O(h) where h is history size
        Space Complexity: O(k) where k is number of unique songs in period
        
        Args:
            days: Number of days to analyze
            
        Returns:
            Dictionary with trending information
        """
        if not self.history:
            return {'error': 'No playback history available'}
        
        cutoff_date = datetime.now() - timedelta(days=days)
        all_history = self.history.get_all_history()
        
        # Filter recent plays
        recent_plays = [
            song for song in all_history
            if song.last_played and song.last_played >= cutoff_date
        ]
        
        if not recent_plays:
            return {'period_days': days, 'total_plays': 0, 'trending_songs': []}
        
        # Count plays per song
        play_counts = {}
        for song in recent_plays:
            song_id = song.song_id
            if song_id not in play_counts:
                play_counts[song_id] = {'song': song, 'count': 0}
            play_counts[song_id]['count'] += 1
        
        # Sort by play count
        trending = sorted(play_counts.values(), key=lambda x: x['count'], reverse=True)
        
        return {
            'period_days': days,
            'total_plays': len(recent_plays),
            'unique_songs': len(play_counts),
            'trending_songs': [
                {
                    'song': item['song'],
                    'play_count': item['count'],
                    'title': item['song'].title,
                    'artist': item['song'].artist
                }
                for item in trending[:10]  # Top 10 trending
            ]
        }
    
    def export_snapshot(self) -> Dict[str, Any]:
        """
        Export complete system snapshot for dashboard.
        
        Time Complexity: O(n) where n is total songs across all components
        Space Complexity: O(n)
        
        Returns:
            Complete dashboard data dictionary
        """
        snapshot_time = datetime.now()
        
        # Generate comprehensive snapshot
        snapshot = {
            'timestamp': snapshot_time,
            'system_info': {
                'total_playlists': len(self.playlists),
                'components_registered': {
                    'history': self.history is not None,
                    'rating_tree': self.rating_tree is not None,
                    'lookup': self.lookup is not None,
                    'sorter': self.sorter is not None
                }
            },
            'top_longest_songs': self.get_top_longest_songs(5),
            'recent_plays': self.get_most_recently_played_songs(5),
            'rating_distribution': self.get_song_count_by_rating(),
            'top_rated_songs': self.get_top_rated_songs(10),
            'artist_statistics': self.get_artist_statistics(),
            'playlist_analytics': self.get_playlist_analytics(),
            'performance_metrics': self.get_performance_metrics(),
            'trending_data': self.get_trending_data(7),
            'system_stats': self._calculate_system_stats()
        }
        
        # Store analytics history
        self.analytics_history.append(self._calculate_system_stats())
        self.last_snapshot_time = snapshot_time
        
        # Keep only last 100 snapshots
        if len(self.analytics_history) > 100:
            self.analytics_history = self.analytics_history[-100:]
        
        return snapshot
    
    def _get_all_unique_songs(self) -> List[Song]:
        """
        Get all unique songs across all playlists.
        
        Time Complexity: O(n) where n is total songs
        Space Complexity: O(n)
        """
        unique_songs = set()
        
        for playlist in self.playlists:
            for song in playlist.get_songs():
                unique_songs.add(song)
        
        return list(unique_songs)
    
    def _calculate_system_stats(self) -> SystemStats:
        """
        Calculate current system statistics.
        
        Time Complexity: O(n) where n is total songs
        Space Complexity: O(1)
        """
        all_songs = self._get_all_unique_songs()
        
        total_songs = len(all_songs)
        total_playlists = len(self.playlists)
        total_plays = len(self.history.get_all_history()) if self.history else 0
        
        # Calculate unique artists
        unique_artists = len(set(song.artist for song in all_songs))
        
        # Calculate averages
        avg_duration = sum(song.duration for song in all_songs) / total_songs if total_songs > 0 else 0
        
        rated_songs = [song for song in all_songs if song.rating > 0]
        avg_rating = sum(song.rating for song in rated_songs) / len(rated_songs) if rated_songs else 0
        
        # Get cache hit rate
        cache_hit_rate = 0
        if self.lookup:
            lookup_stats = self.lookup.get_statistics()
            cache_hit_rate = lookup_stats.get('cache_hit_rate', 0)
        
        return SystemStats(
            total_songs=total_songs,
            total_playlists=total_playlists,
            total_plays=total_plays,
            unique_artists=unique_artists,
            avg_song_duration=avg_duration,
            avg_rating=avg_rating,
            cache_hit_rate=cache_hit_rate,
            timestamp=datetime.now()
        )
    
    def get_analytics_history(self) -> List[SystemStats]:
        """
        Get historical analytics data.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.analytics_history.copy()
    
    def clear_analytics_history(self) -> None:
        """
        Clear analytics history.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.analytics_history.clear()
    
    def __str__(self) -> str:
        """String representation of system snapshot."""
        stats = self._calculate_system_stats()
        return (f"System Snapshot: {stats.total_songs} songs, "
                f"{stats.total_playlists} playlists, "
                f"{stats.total_plays} plays, "
                f"{stats.unique_artists} artists")
