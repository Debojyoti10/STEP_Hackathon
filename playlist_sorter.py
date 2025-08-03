"""
Time-based Sorting using Merge/Quick Sort
Implements efficient sorting algorithms for playlist organization with multiple criteria.

Key Features:
- Multiple sorting algorithms: Merge Sort, Quick Sort, Heap Sort
- Multiple sorting criteria: title, duration, date added, rating
- Performance comparison and analysis
- Ascending/descending order support
"""

import heapq
from typing import List, Callable, Any, Tuple
from datetime import datetime
from song import Song
from enum import Enum

class SortCriteria(Enum):
    """Enumeration of available sorting criteria."""
    TITLE = "title"
    DURATION = "duration"
    ADDED_DATE = "added_date"
    RATING = "rating"
    ARTIST = "artist"
    LAST_PLAYED = "last_played"

class SortOrder(Enum):
    """Enumeration of sort orders."""
    ASCENDING = "asc"
    DESCENDING = "desc"

class PlaylistSorter:
    """
    Advanced sorting system for playlist management.
    
    Implements multiple sorting algorithms with performance tracking
    and supports various sorting criteria.
    """
    
    def __init__(self):
        """
        Initialize playlist sorter.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.comparison_count = 0
        self.swap_count = 0
        self.sort_history: List[dict] = []
    
    def _reset_counters(self) -> None:
        """Reset performance counters."""
        self.comparison_count = 0
        self.swap_count = 0
    
    def _get_sort_key(self, song: Song, criteria: SortCriteria) -> Any:
        """
        Get sort key for a song based on criteria.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            song: Song to get key for
            criteria: Sorting criteria
            
        Returns:
            Comparable value for sorting
        """
        if criteria == SortCriteria.TITLE:
            return song.title.lower()
        elif criteria == SortCriteria.DURATION:
            return song.duration
        elif criteria == SortCriteria.ADDED_DATE:
            return song.added_at
        elif criteria == SortCriteria.RATING:
            return song.rating
        elif criteria == SortCriteria.ARTIST:
            return song.artist.lower()
        elif criteria == SortCriteria.LAST_PLAYED:
            # Handle None values for never-played songs
            return song.last_played if song.last_played else datetime.min
        else:
            return song.title.lower()
    
    def merge_sort(self, songs: List[Song], criteria: SortCriteria, 
                  order: SortOrder = SortOrder.ASCENDING) -> List[Song]:
        """
        Sort songs using Merge Sort algorithm.
        
        Time Complexity: O(n log n) - guaranteed
        Space Complexity: O(n) - for temporary arrays
        
        Args:
            songs: List of songs to sort
            criteria: Sorting criteria
            order: Sort order (ascending/descending)
            
        Returns:
            New sorted list of songs
            
        Advantages:
            - Stable sort (maintains relative order of equal elements)
            - Consistent O(n log n) performance
            - Good for large datasets
        """
        self._reset_counters()
        
        if len(songs) <= 1:
            return songs.copy()
        
        # Create a copy to avoid modifying original list
        result = songs.copy()
        
        def merge_sort_recursive(arr: List[Song], left: int, right: int) -> None:
            """Recursive merge sort implementation."""
            if left < right:
                mid = (left + right) // 2
                
                # Sort left and right halves
                merge_sort_recursive(arr, left, mid)
                merge_sort_recursive(arr, mid + 1, right)
                
                # Merge sorted halves
                merge(arr, left, mid, right)
        
        def merge(arr: List[Song], left: int, mid: int, right: int) -> None:
            """Merge two sorted subarrays."""
            # Create temporary arrays
            left_arr = arr[left:mid + 1]
            right_arr = arr[mid + 1:right + 1]
            
            i = j = 0
            k = left
            
            # Merge arrays in sorted order
            while i < len(left_arr) and j < len(right_arr):
                self.comparison_count += 1
                
                left_key = self._get_sort_key(left_arr[i], criteria)
                right_key = self._get_sort_key(right_arr[j], criteria)
                
                if order == SortOrder.ASCENDING:
                    condition = left_key <= right_key
                else:
                    condition = left_key >= right_key
                
                if condition:
                    arr[k] = left_arr[i]
                    i += 1
                else:
                    arr[k] = right_arr[j]
                    j += 1
                k += 1
                self.swap_count += 1
            
            # Copy remaining elements
            while i < len(left_arr):
                arr[k] = left_arr[i]
                i += 1
                k += 1
                self.swap_count += 1
            
            while j < len(right_arr):
                arr[k] = right_arr[j]
                j += 1
                k += 1
                self.swap_count += 1
        
        merge_sort_recursive(result, 0, len(result) - 1)
        
        # Record performance
        self._record_sort_performance("Merge Sort", len(songs), criteria, order)
        
        return result
    
    def quick_sort(self, songs: List[Song], criteria: SortCriteria,
                  order: SortOrder = SortOrder.ASCENDING) -> List[Song]:
        """
        Sort songs using Quick Sort algorithm.
        
        Time Complexity: O(n log n) average, O(n²) worst case
        Space Complexity: O(log n) - for recursion stack
        
        Args:
            songs: List of songs to sort
            criteria: Sorting criteria
            order: Sort order (ascending/descending)
            
        Returns:
            New sorted list of songs
            
        Advantages:
            - In-place sorting (low memory usage)
            - Fast average case performance
            - Good for medium-sized datasets
        """
        self._reset_counters()
        
        if len(songs) <= 1:
            return songs.copy()
        
        result = songs.copy()
        
        def quick_sort_recursive(arr: List[Song], low: int, high: int) -> None:
            """Recursive quick sort implementation."""
            if low < high:
                # Partition array and get pivot index
                pivot_idx = partition(arr, low, high)
                
                # Sort left and right partitions
                quick_sort_recursive(arr, low, pivot_idx - 1)
                quick_sort_recursive(arr, pivot_idx + 1, high)
        
        def partition(arr: List[Song], low: int, high: int) -> int:
            """Partition array around pivot."""
            # Choose last element as pivot
            pivot = self._get_sort_key(arr[high], criteria)
            
            i = low - 1  # Index of smaller element
            
            for j in range(low, high):
                self.comparison_count += 1
                current_key = self._get_sort_key(arr[j], criteria)
                
                if order == SortOrder.ASCENDING:
                    condition = current_key <= pivot
                else:
                    condition = current_key >= pivot
                
                if condition:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    self.swap_count += 1
            
            # Place pivot in correct position
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            self.swap_count += 1
            
            return i + 1
        
        quick_sort_recursive(result, 0, len(result) - 1)
        
        # Record performance
        self._record_sort_performance("Quick Sort", len(songs), criteria, order)
        
        return result
    
    def heap_sort(self, songs: List[Song], criteria: SortCriteria,
                 order: SortOrder = SortOrder.ASCENDING) -> List[Song]:
        """
        Sort songs using Heap Sort algorithm.
        
        Time Complexity: O(n log n) - guaranteed
        Space Complexity: O(1) - in-place sorting
        
        Args:
            songs: List of songs to sort
            criteria: Sorting criteria
            order: Sort order (ascending/descending)
            
        Returns:
            New sorted list of songs
            
        Advantages:
            - Guaranteed O(n log n) performance
            - In-place sorting
            - Good worst-case performance
        """
        self._reset_counters()
        
        if len(songs) <= 1:
            return songs.copy()
        
        result = songs.copy()
        n = len(result)
        
        def heapify(arr: List[Song], n: int, i: int) -> None:
            """Heapify subtree rooted at index i."""
            largest = i  # Initialize largest as root
            left = 2 * i + 1
            right = 2 * i + 2
            
            # Check if left child exists and is greater than root
            if left < n:
                self.comparison_count += 1
                left_key = self._get_sort_key(arr[left], criteria)
                largest_key = self._get_sort_key(arr[largest], criteria)
                
                if order == SortOrder.ASCENDING:
                    condition = left_key > largest_key
                else:
                    condition = left_key < largest_key
                
                if condition:
                    largest = left
            
            # Check if right child exists and is greater than largest so far
            if right < n:
                self.comparison_count += 1
                right_key = self._get_sort_key(arr[right], criteria)
                largest_key = self._get_sort_key(arr[largest], criteria)
                
                if order == SortOrder.ASCENDING:
                    condition = right_key > largest_key
                else:
                    condition = right_key < largest_key
                
                if condition:
                    largest = right
            
            # If largest is not root, swap and continue heapifying
            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                self.swap_count += 1
                heapify(arr, n, largest)
        
        # Build max heap
        for i in range(n // 2 - 1, -1, -1):
            heapify(result, n, i)
        
        # Extract elements from heap one by one
        for i in range(n - 1, 0, -1):
            # Move current root to end
            result[0], result[i] = result[i], result[0]
            self.swap_count += 1
            
            # Call heapify on reduced heap
            heapify(result, i, 0)
        
        # Record performance
        self._record_sort_performance("Heap Sort", len(songs), criteria, order)
        
        return result
    
    def hybrid_sort(self, songs: List[Song], criteria: SortCriteria,
                   order: SortOrder = SortOrder.ASCENDING) -> List[Song]:
        """
        Hybrid sorting algorithm that chooses best method based on data size.
        
        Time Complexity: O(n log n) average
        Space Complexity: Varies based on chosen algorithm
        
        Args:
            songs: List of songs to sort
            criteria: Sorting criteria
            order: Sort order
            
        Returns:
            Sorted list of songs
            
        Strategy:
            - Small lists (< 50): Use insertion sort
            - Medium lists (50-1000): Use quick sort
            - Large lists (> 1000): Use merge sort
        """
        n = len(songs)
        
        if n < 50:
            # Use simple insertion sort for small lists
            return self._insertion_sort(songs, criteria, order)
        elif n < 1000:
            # Use quick sort for medium lists
            return self.quick_sort(songs, criteria, order)
        else:
            # Use merge sort for large lists
            return self.merge_sort(songs, criteria, order)
    
    def _insertion_sort(self, songs: List[Song], criteria: SortCriteria,
                       order: SortOrder) -> List[Song]:
        """
        Simple insertion sort for small datasets.
        
        Time Complexity: O(n²)
        Space Complexity: O(1)
        """
        self._reset_counters()
        result = songs.copy()
        
        for i in range(1, len(result)):
            key_song = result[i]
            key = self._get_sort_key(key_song, criteria)
            j = i - 1
            
            while j >= 0:
                self.comparison_count += 1
                current_key = self._get_sort_key(result[j], criteria)
                
                if order == SortOrder.ASCENDING:
                    condition = current_key > key
                else:
                    condition = current_key < key
                
                if condition:
                    result[j + 1] = result[j]
                    j -= 1
                    self.swap_count += 1
                else:
                    break
            
            result[j + 1] = key_song
            if j + 1 != i:
                self.swap_count += 1
        
        self._record_sort_performance("Insertion Sort", len(songs), criteria, order)
        return result
    
    def multi_criteria_sort(self, songs: List[Song], 
                           criteria_list: List[Tuple[SortCriteria, SortOrder]]) -> List[Song]:
        """
        Sort by multiple criteria in order of priority.
        
        Time Complexity: O(n log n * k) where k is number of criteria
        Space Complexity: O(n)
        
        Args:
            songs: List of songs to sort
            criteria_list: List of (criteria, order) tuples in priority order
            
        Returns:
            Sorted list of songs
            
        Example:
            Sort by rating (desc), then by title (asc):
            [(SortCriteria.RATING, SortOrder.DESCENDING),
             (SortCriteria.TITLE, SortOrder.ASCENDING)]
        """
        if not criteria_list or not songs:
            return songs.copy()
        
        result = songs.copy()
        
        # Sort by criteria in reverse order (least important first)
        for criteria, order in reversed(criteria_list):
            result = self.merge_sort(result, criteria, order)
        
        return result
    
    def _record_sort_performance(self, algorithm: str, size: int, 
                                criteria: SortCriteria, order: SortOrder) -> None:
        """Record sorting performance statistics."""
        performance = {
            'algorithm': algorithm,
            'size': size,
            'criteria': criteria.value,
            'order': order.value,
            'comparisons': self.comparison_count,
            'swaps': self.swap_count,
            'timestamp': datetime.now()
        }
        self.sort_history.append(performance)
    
    def compare_algorithms(self, songs: List[Song], criteria: SortCriteria) -> dict:
        """
        Compare performance of different sorting algorithms.
        
        Time Complexity: O(n log n * k) where k is number of algorithms
        Space Complexity: O(n * k)
        
        Args:
            songs: Songs to sort (for testing)
            criteria: Sorting criteria
            
        Returns:
            Dictionary with performance comparison
        """
        algorithms = [
            ("Merge Sort", self.merge_sort),
            ("Quick Sort", self.quick_sort),
            ("Heap Sort", self.heap_sort),
            ("Hybrid Sort", self.hybrid_sort)
        ]
        
        results = {}
        
        for name, sort_func in algorithms:
            # Time the sorting operation
            start_time = datetime.now()
            sorted_songs = sort_func(songs, criteria)
            end_time = datetime.now()
            
            duration = (end_time - start_time).total_seconds() * 1000  # milliseconds
            
            results[name] = {
                'duration_ms': duration,
                'comparisons': self.comparison_count,
                'swaps': self.swap_count,
                'memory_efficient': name in ["Quick Sort", "Heap Sort"],
                'stable': name == "Merge Sort"
            }
        
        return results
    
    def get_sort_history(self) -> List[dict]:
        """
        Get history of sorting operations.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.sort_history.copy()
    
    def clear_history(self) -> None:
        """
        Clear sorting history.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.sort_history.clear()
    
    def __str__(self) -> str:
        """String representation of sorter."""
        return f"PlaylistSorter: {len(self.sort_history)} operations performed"
