"""
Song Rating Tree using Binary Search Tree (BST)
Implements efficient song organization and retrieval by user ratings (1-5 stars).

Key Features:
- BST implementation for O(log n) average case operations
- Rating-based indexing with bucket storage for same-rated songs
- Fast insertion, deletion, and search by rating
- In-order traversal for sorted rating access
"""

from typing import Optional, List, Dict
from song import Song

class RatingNode:
    """
    Node in the BST representing a rating bucket.
    
    Each node contains:
    - A rating value (1-5)
    - A list of songs with that rating
    - Left and right child pointers
    """
    
    def __init__(self, rating: int):
        """
        Initialize rating node.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        
        Args:
            rating: Rating value (1-5)
        """
        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5")
        
        self.rating = rating
        self.songs: List[Song] = []  # Bucket for songs with this rating
        self.left: Optional['RatingNode'] = None
        self.right: Optional['RatingNode'] = None
    
    def add_song(self, song: Song) -> None:
        """
        Add song to this rating bucket.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if song not in self.songs:
            self.songs.append(song)
    
    def remove_song(self, song: Song) -> bool:
        """
        Remove song from this rating bucket.
        
        Time Complexity: O(k) where k is number of songs in bucket
        Space Complexity: O(1)
        
        Returns:
            True if song was removed, False if not found
        """
        try:
            self.songs.remove(song)
            return True
        except ValueError:
            return False
    
    def get_song_count(self) -> int:
        """
        Get number of songs in this rating bucket.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return len(self.songs)

class SongRatingTree:
    """
    Binary Search Tree for organizing songs by rating.
    
    Provides efficient operations for:
    - Inserting songs with ratings
    - Searching songs by rating
    - Deleting songs
    - Getting songs in rating order
    """
    
    def __init__(self):
        """
        Initialize empty rating tree.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.root: Optional[RatingNode] = None
        self.total_songs = 0
    
    def insert_song(self, song: Song, rating: int) -> bool:
        """
        Insert song with given rating into the tree.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(1)
        
        Args:
            song: Song to insert
            rating: Rating for the song (1-5)
            
        Returns:
            True if inserted successfully
        """
        if not 1 <= rating <= 5:
            return False
        
        # Update song rating
        song.set_rating(rating)
        
        if self.root is None:
            self.root = RatingNode(rating)
            self.root.add_song(song)
            self.total_songs += 1
            return True
        
        return self._insert_recursive(self.root, song, rating)
    
    def _insert_recursive(self, node: RatingNode, song: Song, rating: int) -> bool:
        """
        Recursive helper for insertion.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(log n) for recursion stack
        """
        if rating == node.rating:
            # Add to existing bucket
            if song not in node.songs:
                node.add_song(song)
                self.total_songs += 1
                return True
            return False
        elif rating < node.rating:
            if node.left is None:
                node.left = RatingNode(rating)
                node.left.add_song(song)
                self.total_songs += 1
                return True
            else:
                return self._insert_recursive(node.left, song, rating)
        else:  # rating > node.rating
            if node.right is None:
                node.right = RatingNode(rating)
                node.right.add_song(song)
                self.total_songs += 1
                return True
            else:
                return self._insert_recursive(node.right, song, rating)
    
    def search_by_rating(self, rating: int) -> List[Song]:
        """
        Search for all songs with given rating.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(k) where k is number of songs with the rating
        
        Args:
            rating: Rating to search for (1-5)
            
        Returns:
            List of songs with the specified rating
        """
        if not 1 <= rating <= 5:
            return []
        
        node = self._search_node(self.root, rating)
        return node.songs.copy() if node else []
    
    def _search_node(self, node: Optional[RatingNode], rating: int) -> Optional[RatingNode]:
        """
        Search for node with given rating.
        
        Time Complexity: O(log n) average, O(n) worst case
        Space Complexity: O(1)
        """
        if node is None:
            return None
        
        if rating == node.rating:
            return node
        elif rating < node.rating:
            return self._search_node(node.left, rating)
        else:
            return self._search_node(node.right, rating)
    
    def delete_song(self, song_id: str) -> bool:
        """
        Delete song by ID from the tree.
        
        Time Complexity: O(n) - needs to search all nodes
        Space Complexity: O(log n) for recursion stack
        
        Args:
            song_id: ID of song to delete
            
        Returns:
            True if song was found and deleted
        """
        return self._delete_song_recursive(self.root, song_id)
    
    def _delete_song_recursive(self, node: Optional[RatingNode], song_id: str) -> bool:
        """
        Recursive helper to delete song from tree.
        
        Time Complexity: O(n) in worst case
        Space Complexity: O(log n) for recursion stack
        """
        if node is None:
            return False
        
        # Check current node's songs
        for song in node.songs[:]:  # Copy list to avoid modification during iteration
            if song.song_id == song_id:
                node.remove_song(song)
                self.total_songs -= 1
                
                # If bucket is empty, we could remove the node
                # For simplicity, we keep empty nodes
                return True
        
        # Search in left and right subtrees
        found_left = self._delete_song_recursive(node.left, song_id)
        found_right = self._delete_song_recursive(node.right, song_id)
        
        return found_left or found_right
    
    def get_songs_by_rating_range(self, min_rating: int, max_rating: int) -> List[Song]:
        """
        Get all songs within a rating range.
        
        Time Complexity: O(n) where n is total number of songs
        Space Complexity: O(k) where k is number of songs in range
        
        Args:
            min_rating: Minimum rating (inclusive)
            max_rating: Maximum rating (inclusive)
            
        Returns:
            List of songs within the rating range
        """
        if not (1 <= min_rating <= 5 and 1 <= max_rating <= 5 and min_rating <= max_rating):
            return []
        
        result = []
        self._range_search(self.root, min_rating, max_rating, result)
        return result
    
    def _range_search(self, node: Optional[RatingNode], min_rating: int, max_rating: int, result: List[Song]) -> None:
        """
        Recursive helper for range search.
        
        Time Complexity: O(n) in worst case
        Space Complexity: O(log n) for recursion stack
        """
        if node is None:
            return
        
        # If current rating is in range, add songs
        if min_rating <= node.rating <= max_rating:
            result.extend(node.songs)
        
        # Recursively search left subtree if needed
        if node.rating > min_rating and node.left:
            self._range_search(node.left, min_rating, max_rating, result)
        
        # Recursively search right subtree if needed
        if node.rating < max_rating and node.right:
            self._range_search(node.right, min_rating, max_rating, result)
    
    def get_top_rated_songs(self, count: int = 10) -> List[Song]:
        """
        Get top-rated songs (5-star first, then 4-star, etc.).
        
        Time Complexity: O(n) where n is total number of songs
        Space Complexity: O(k) where k is min(count, total_songs)
        
        Args:
            count: Maximum number of songs to return
            
        Returns:
            List of top-rated songs
        """
        result = []
        self._get_songs_desc_order(self.root, result)
        return result[:count]
    
    def _get_songs_desc_order(self, node: Optional[RatingNode], result: List[Song]) -> None:
        """
        In-order traversal in descending order (right-root-left).
        
        Time Complexity: O(n)
        Space Complexity: O(log n) for recursion stack
        """
        if node is None:
            return
        
        # Visit right subtree first (higher ratings)
        self._get_songs_desc_order(node.right, result)
        
        # Visit current node
        result.extend(node.songs)
        
        # Visit left subtree (lower ratings)
        self._get_songs_desc_order(node.left, result)
    
    def get_rating_statistics(self) -> Dict[int, int]:
        """
        Get count of songs for each rating.
        
        Time Complexity: O(n) where n is number of nodes in tree
        Space Complexity: O(1) - fixed size output (5 ratings)
        
        Returns:
            Dictionary mapping rating to song count
        """
        stats = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        self._collect_stats(self.root, stats)
        return stats
    
    def _collect_stats(self, node: Optional[RatingNode], stats: Dict[int, int]) -> None:
        """
        Recursive helper to collect rating statistics.
        
        Time Complexity: O(n)
        Space Complexity: O(log n) for recursion stack
        """
        if node is None:
            return
        
        stats[node.rating] = node.get_song_count()
        self._collect_stats(node.left, stats)
        self._collect_stats(node.right, stats)
    
    def is_empty(self) -> bool:
        """
        Check if tree is empty.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.root is None
    
    def get_total_songs(self) -> int:
        """
        Get total number of songs in tree.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        return self.total_songs
    
    def clear(self) -> None:
        """
        Clear all songs from tree.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        self.root = None
        self.total_songs = 0
    
    def __str__(self) -> str:
        """
        String representation of the rating tree.
        
        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        if self.is_empty():
            return "Rating tree is empty"
        
        stats = self.get_rating_statistics()
        stats_str = "\n".join([f"{rating} stars: {count} songs" for rating, count in sorted(stats.items(), reverse=True)])
        return f"Song Rating Tree ({self.total_songs} total songs):\n{stats_str}"
