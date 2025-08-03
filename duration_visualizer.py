"""
Play Duration Visualizer for PlayWise Music Engine
=================================================

This module implements a comprehensive duration visualization system that provides
real-time analytics about playlist and song durations. It uses efficient aggregation
algorithms with Min/Max Heap tracking for optimal performance.

Data Structures Used:
- Min-Heap: For tracking shortest songs (O(log n) operations)
- Max-Heap: For tracking longest songs (O(log n) operations)  
- Array/List: For efficient traversal and aggregation

Time Complexity Analysis:
- add_song: O(log n) - heap operations
- remove_song: O(log n) - heap operations
- get_total_duration: O(1) - cached value
- get_shortest_song: O(1) - heap peek
- get_longest_song: O(1) - heap peek
- calculate_statistics: O(1) for most metrics

Space Complexity: O(n) where n is the number of songs being tracked
"""

from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime, timedelta
import heapq
from dataclasses import dataclass
from song import Song

@dataclass
class DurationStats:
    """
    Data class for duration statistics.
    """
    total_duration: int
    average_duration: float
    shortest_duration: int
    longest_duration: int
    song_count: int
    median_duration: float
    standard_deviation: float

class PlayDurationVisualizer:
    """
    Play Duration Visualizer implementation using Min/Max Heaps for efficient tracking.
    
    This class provides real-time duration analytics for playlists and songs,
    using heap data structures for optimal performance in finding extremes.
    
    Features:
    - Real-time total duration tracking
    - Shortest/Longest song identification using heaps
    - Statistical analysis (average, median, standard deviation)
    - Duration distribution analysis
    - Performance-optimized aggregation
    - Memory-efficient implementation
    
    Time Complexity Analysis:
    - add_song: O(log n) - heap insertion operations
    - remove_song: O(log n) - heap operations (with lazy deletion)
    - get_extremes: O(1) - heap peek operations
    - get_statistics: O(1) for cached values, O(n log n) for full recalculation
    - duration_distribution: O(n) for categorization
    
    Space Complexity: O(n) where n is the number of songs
    """
    
    def __init__(self):
        """
        Initialize the duration visualizer system.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        # Core tracking data structures
        self._songs: Dict[str, Song] = {}  # song_id -> Song mapping
        
        # Min-Heap for shortest songs (duration, song_id)
        self._min_heap: List[Tuple[int, str]] = []
        
        # Max-Heap for longest songs (negative duration for max behavior, song_id)
        self._max_heap: List[Tuple[int, str]] = []
        
        # Aggregated metrics (cached for O(1) access)
        self._total_duration: int = 0
        self._song_count: int = 0
        
        # Statistical data (recalculated when needed)
        self._stats_cache: Optional[DurationStats] = None
        self._cache_timestamp: Optional[datetime] = None
        self._cache_valid: bool = False
        
        # Duration tracking for detailed analysis
        self._duration_list: List[int] = []  # For median and std dev calculations
        self._removed_songs: set = set()  # For lazy deletion in heaps
        
        # Performance metrics
        self._operations_count: int = 0
        self._last_update: Optional[datetime] = None
    
    def add_song(self, song: Song) -> None:
        """
        Add a song to the duration tracking system.
        
        Args:
            song: Song object to add
            
        Time Complexity: O(log n) - heap insertion operations
        Space Complexity: O(1) for single song addition
        """
        if not song or song.song_id in self._songs:
            return
        
        # Add to main tracking
        self._songs[song.song_id] = song
        duration = song.duration
        
        # Update aggregated metrics
        self._total_duration += duration
        self._song_count += 1
        
        # Add to heaps for min/max tracking
        heapq.heappush(self._min_heap, (duration, song.song_id))
        heapq.heappush(self._max_heap, (-duration, song.song_id))  # Negative for max-heap behavior
        
        # Add to duration list for statistical calculations
        self._duration_list.append(duration)
        
        # Invalidate cache
        self._cache_valid = False
        self._operations_count += 1
        self._last_update = datetime.now()
    
    def remove_song(self, song_id: str) -> bool:
        """
        Remove a song from the duration tracking system.
        
        Uses lazy deletion for heaps to maintain O(log n) performance.
        
        Args:
            song_id: ID of the song to remove
            
        Returns:
            True if song was removed, False if not found
            
        Time Complexity: O(log n) for heap operations (lazy deletion)
        Space Complexity: O(1)
        """
        if song_id not in self._songs:
            return False
        
        song = self._songs[song_id]
        duration = song.duration
        
        # Remove from main tracking
        del self._songs[song_id]
        
        # Update aggregated metrics
        self._total_duration -= duration
        self._song_count -= 1
        
        # Mark for lazy deletion in heaps
        self._removed_songs.add(song_id)
        
        # Remove from duration list
        if duration in self._duration_list:
            self._duration_list.remove(duration)
        
        # Clean up heaps if they get too polluted
        if len(self._removed_songs) > len(self._songs) / 2:
            self._clean_heaps()
        
        # Invalidate cache
        self._cache_valid = False
        self._operations_count += 1
        self._last_update = datetime.now()
        
        return True
    
    def _clean_heaps(self) -> None:
        """
        Clean removed songs from heaps (lazy deletion cleanup).
        
        Time Complexity: O(n log n) - rebuild heaps
        Space Complexity: O(n) for new heaps
        """
        # Rebuild min heap
        valid_min_entries = []
        for duration, song_id in self._min_heap:
            if song_id not in self._removed_songs and song_id in self._songs:
                valid_min_entries.append((duration, song_id))
        
        self._min_heap = valid_min_entries
        heapq.heapify(self._min_heap)
        
        # Rebuild max heap
        valid_max_entries = []
        for neg_duration, song_id in self._max_heap:
            if song_id not in self._removed_songs and song_id in self._songs:
                valid_max_entries.append((neg_duration, song_id))
        
        self._max_heap = valid_max_entries
        heapq.heapify(self._max_heap)
        
        # Clear removed songs set
        self._removed_songs.clear()
    
    def get_total_duration(self) -> int:
        """
        Get total duration of all tracked songs.
        
        Returns:
            Total duration in seconds
            
        Time Complexity: O(1) - cached value
        Space Complexity: O(1)
        """
        return self._total_duration
    
    def get_total_duration_formatted(self) -> str:
        """
        Get total duration formatted as human-readable string.
        
        Returns:
            Formatted duration string (e.g., "2:30:45")
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        total_seconds = self._total_duration
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        if hours > 0:
            return f"{hours}:{minutes:02d}:{seconds:02d}"
        else:
            return f"{minutes}:{seconds:02d}"
    
    def get_shortest_song(self) -> Optional[Song]:
        """
        Get the shortest song using Min-Heap.
        
        Returns:
            Song object with shortest duration, or None if no songs
            
        Time Complexity: O(1) average, O(log n) worst case (with cleanup)
        Space Complexity: O(1)
        """
        while self._min_heap:
            duration, song_id = self._min_heap[0]
            
            # Check if song is still valid (not removed)
            if song_id not in self._removed_songs and song_id in self._songs:
                return self._songs[song_id]
            
            # Remove invalid entry and continue
            heapq.heappop(self._min_heap)
        
        return None
    
    def get_longest_song(self) -> Optional[Song]:
        """
        Get the longest song using Max-Heap.
        
        Returns:
            Song object with longest duration, or None if no songs
            
        Time Complexity: O(1) average, O(log n) worst case (with cleanup)
        Space Complexity: O(1)
        """
        while self._max_heap:
            neg_duration, song_id = self._max_heap[0]
            
            # Check if song is still valid (not removed)
            if song_id not in self._removed_songs and song_id in self._songs:
                return self._songs[song_id]
            
            # Remove invalid entry and continue
            heapq.heappop(self._max_heap)
        
        return None
    
    def get_top_shortest_songs(self, count: int = 5) -> List[Song]:
        """
        Get the top N shortest songs.
        
        Args:
            count: Number of shortest songs to return
            
        Returns:
            List of shortest songs
            
        Time Complexity: O(k log n) where k is count
        Space Complexity: O(k) for result list
        """
        if not self._songs or count <= 0:
            return []
        
        # Create a copy of min heap for non-destructive traversal
        heap_copy = self._min_heap.copy()
        shortest_songs = []
        
        while heap_copy and len(shortest_songs) < count:
            duration, song_id = heapq.heappop(heap_copy)
            
            if song_id not in self._removed_songs and song_id in self._songs:
                shortest_songs.append(self._songs[song_id])
        
        return shortest_songs
    
    def get_top_longest_songs(self, count: int = 5) -> List[Song]:
        """
        Get the top N longest songs.
        
        Args:
            count: Number of longest songs to return
            
        Returns:
            List of longest songs
            
        Time Complexity: O(k log n) where k is count
        Space Complexity: O(k) for result list
        """
        if not self._songs or count <= 0:
            return []
        
        # Create a copy of max heap for non-destructive traversal
        heap_copy = self._max_heap.copy()
        longest_songs = []
        
        while heap_copy and len(longest_songs) < count:
            neg_duration, song_id = heapq.heappop(heap_copy)
            
            if song_id not in self._removed_songs and song_id in self._songs:
                longest_songs.append(self._songs[song_id])
        
        return longest_songs
    
    def calculate_statistics(self, force_recalculate: bool = False) -> DurationStats:
        """
        Calculate comprehensive duration statistics.
        
        Args:
            force_recalculate: Force recalculation even if cache is valid
            
        Returns:
            DurationStats object with all statistics
            
        Time Complexity: O(1) if cached, O(n log n) for full calculation
        Space Complexity: O(n) for calculations
        """
        # Return cached stats if valid and not forcing recalculation
        if self._cache_valid and not force_recalculate and self._stats_cache:
            return self._stats_cache
        
        if self._song_count == 0:
            return DurationStats(
                total_duration=0,
                average_duration=0.0,
                shortest_duration=0,
                longest_duration=0,
                song_count=0,
                median_duration=0.0,
                standard_deviation=0.0
            )
        
        # Calculate basic statistics
        average_duration = self._total_duration / self._song_count
        
        # Get extremes
        shortest_song = self.get_shortest_song()
        longest_song = self.get_longest_song()
        
        shortest_duration = shortest_song.duration if shortest_song else 0
        longest_duration = longest_song.duration if longest_song else 0
        
        # Calculate median
        sorted_durations = sorted(self._duration_list)
        n = len(sorted_durations)
        if n % 2 == 0:
            median_duration = (sorted_durations[n//2 - 1] + sorted_durations[n//2]) / 2
        else:
            median_duration = sorted_durations[n//2]
        
        # Calculate standard deviation
        variance = sum((d - average_duration) ** 2 for d in self._duration_list) / self._song_count
        standard_deviation = variance ** 0.5
        
        # Create stats object
        stats = DurationStats(
            total_duration=self._total_duration,
            average_duration=average_duration,
            shortest_duration=shortest_duration,
            longest_duration=longest_duration,
            song_count=self._song_count,
            median_duration=median_duration,
            standard_deviation=standard_deviation
        )
        
        # Cache the results
        self._stats_cache = stats
        self._cache_timestamp = datetime.now()
        self._cache_valid = True
        
        return stats
    
    def get_duration_distribution(self, bucket_count: int = 10) -> Dict[str, int]:
        """
        Get duration distribution across specified buckets.
        
        Args:
            bucket_count: Number of duration buckets to create
            
        Returns:
            Dictionary mapping duration ranges to song counts
            
        Time Complexity: O(n) for categorization
        Space Complexity: O(b) where b is bucket_count
        """
        if not self._duration_list or bucket_count <= 0:
            return {}
        
        min_duration = min(self._duration_list)
        max_duration = max(self._duration_list)
        
        if min_duration == max_duration:
            return {f"{min_duration}s": len(self._duration_list)}
        
        # Calculate bucket size
        bucket_size = (max_duration - min_duration) / bucket_count
        
        # Initialize buckets
        distribution = {}
        for i in range(bucket_count):
            bucket_start = min_duration + i * bucket_size
            bucket_end = bucket_start + bucket_size
            
            if i == bucket_count - 1:  # Last bucket includes max value
                bucket_key = f"{int(bucket_start)}-{int(bucket_end)}s"
            else:
                bucket_key = f"{int(bucket_start)}-{int(bucket_end-1)}s"
            
            distribution[bucket_key] = 0
        
        # Categorize durations
        for duration in self._duration_list:
            bucket_index = min(int((duration - min_duration) // bucket_size), bucket_count - 1)
            bucket_start = min_duration + bucket_index * bucket_size
            bucket_end = bucket_start + bucket_size
            
            if bucket_index == bucket_count - 1:
                bucket_key = f"{int(bucket_start)}-{int(bucket_end)}s"
            else:
                bucket_key = f"{int(bucket_start)}-{int(bucket_end-1)}s"
            
            distribution[bucket_key] += 1
        
        return distribution
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """
        Get performance metrics for the visualizer system.
        
        Returns:
            Dictionary containing performance information
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        heap_efficiency = 1.0
        if self._songs:
            valid_min_entries = sum(1 for _, song_id in self._min_heap 
                                   if song_id not in self._removed_songs and song_id in self._songs)
            heap_efficiency = valid_min_entries / len(self._min_heap) if self._min_heap else 1.0
        
        return {
            'total_operations': self._operations_count,
            'songs_tracked': self._song_count,
            'heap_efficiency': heap_efficiency,
            'removed_songs_pending': len(self._removed_songs),
            'cache_valid': self._cache_valid,
            'last_update': self._last_update,
            'memory_efficiency': self._calculate_memory_efficiency()
        }
    
    def _calculate_memory_efficiency(self) -> float:
        """
        Calculate memory efficiency of the data structures.
        
        Returns:
            Memory efficiency as a percentage
            
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if not self._songs:
            return 100.0
        
        # Calculate useful vs total entries in heaps
        total_heap_entries = len(self._min_heap) + len(self._max_heap)
        useful_heap_entries = self._song_count * 2  # Each song should appear in both heaps
        
        if total_heap_entries == 0:
            return 100.0
        
        efficiency = (useful_heap_entries / total_heap_entries) * 100
        return min(efficiency, 100.0)
    
    def optimize_performance(self) -> Dict[str, Any]:
        """
        Optimize the performance of the visualizer system.
        
        Returns:
            Dictionary containing optimization results
            
        Time Complexity: O(n log n) for heap cleanup
        Space Complexity: O(n) for rebuilding
        """
        before_metrics = self.get_performance_metrics()
        
        # Clean up heaps
        self._clean_heaps()
        
        # Invalidate and recalculate cache
        self._cache_valid = False
        self.calculate_statistics(force_recalculate=True)
        
        after_metrics = self.get_performance_metrics()
        
        return {
            'optimization_performed': True,
            'removed_entries_cleaned': before_metrics['removed_songs_pending'],
            'heap_efficiency_before': before_metrics['heap_efficiency'],
            'heap_efficiency_after': after_metrics['heap_efficiency'],
            'memory_efficiency_improvement': after_metrics['memory_efficiency'] - before_metrics['memory_efficiency']
        }
    
    def export_visualization_data(self) -> Dict[str, Any]:
        """
        Export all visualization data for external analysis.
        
        Returns:
            Dictionary containing all visualization data
            
        Time Complexity: O(n log n) for sorting operations
        Space Complexity: O(n) for export data
        """
        stats = self.calculate_statistics()
        
        return {
            'statistics': {
                'total_duration': stats.total_duration,
                'total_duration_formatted': self.get_total_duration_formatted(),
                'average_duration': stats.average_duration,
                'shortest_duration': stats.shortest_duration,
                'longest_duration': stats.longest_duration,
                'song_count': stats.song_count,
                'median_duration': stats.median_duration,
                'standard_deviation': stats.standard_deviation
            },
            'extremes': {
                'shortest_songs': [song.get_metadata() for song in self.get_top_shortest_songs(5)],
                'longest_songs': [song.get_metadata() for song in self.get_top_longest_songs(5)]
            },
            'distribution': self.get_duration_distribution(),
            'performance_metrics': self.get_performance_metrics(),
            'export_timestamp': datetime.now().isoformat()
        }
    
    def clear_all_data(self) -> None:
        """
        Clear all tracked data from the visualizer.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self._songs.clear()
        self._min_heap.clear()
        self._max_heap.clear()
        self._duration_list.clear()
        self._removed_songs.clear()
        
        self._total_duration = 0
        self._song_count = 0
        self._stats_cache = None
        self._cache_valid = False
        self._operations_count = 0
        self._last_update = None
    
    def __len__(self) -> int:
        """
        Return the number of songs being tracked.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self._song_count
    
    def __str__(self) -> str:
        """
        String representation of the visualizer.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if self._song_count == 0:
            return "PlayDurationVisualizer: No songs tracked"
        
        total_formatted = self.get_total_duration_formatted()
        return f"PlayDurationVisualizer: {self._song_count} songs, Total: {total_formatted}"
