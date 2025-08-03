"""
PlayWise Music Playlist Management Engine - Demo & Testing
==========================================================

This is the main demonstration file for the PlayWise music playlist management engine.
It showcases all the data structures and algorithms implemented for the hackathon:

1. Playlist Engine (Doubly Linked Lists) - O(1) insertion/deletion
2. Playback History (Stack) - LIFO undo functionality  
3. Song Rating Tree (BST) - O(log n) rating-based search
4. Song Lookup (HashMap) - O(1) instant song retrieval
5. Playlist Sorter (Multiple algorithms) - O(n log n) sorting
6. System Snapshot (Analytics) - Real-time dashboard

SPECIALIZED FEATURES (NEW):
7. Artist Blocklist (HashSet) - O(1) artist filtering
8. Duration Visualizer (Min/Max Heaps) - Real-time duration analytics

Architecture & Engineering Documentation:
- All functions annotated with time/space complexity
- Modular design with clear separation of concerns
- Comprehensive error handling and edge cases
- Performance tracking and optimization features

Author: PlayWise Development Team
Date: August 2025
"""

from playwise_engine import PlayWiseEngine
from playlist_sorter import SortCriteria, SortOrder
from datetime import datetime
import time

def demonstrate_playlist_engine():
    """
    Demonstrate playlist management using doubly linked lists.
    
    Features tested:
    - Creating playlists
    - Adding songs at different positions
    - Moving songs between positions
    - Reversing playlist order
    - Deleting songs
    
    Time Complexity Analysis:
    - add_song: O(n) for position insertion, O(1) for append
    - delete_song: O(n) for index lookup
    - move_song: O(n) for position operations
    - reverse_playlist: O(n) for in-place reversal
    """
    print("\n" + "="*60)
    print("🎵 PLAYLIST ENGINE DEMONSTRATION (Doubly Linked Lists)")
    print("="*60)
    
    engine = PlayWiseEngine("Demo Engine")
    
    # Create playlists
    rock_playlist = engine.create_playlist("My Rock Collection")
    pop_playlist = engine.create_playlist("Pop Hits")
    
    # Add songs to rock playlist
    print("\n📝 Adding songs to Rock playlist...")
    songs_data = [
        ("Bohemian Rhapsody", "Queen", 355),
        ("Stairway to Heaven", "Led Zeppelin", 482),
        ("Hotel California", "Eagles", 391),
        ("Sweet Child O' Mine", "Guns N' Roses", 356),
        ("November Rain", "Guns N' Roses", 537)
    ]
    
    song_ids = []
    for title, artist, duration in songs_data:
        song_id = engine.add_song_to_playlist(rock_playlist, title, artist, duration)
        song_ids.append(song_id)
    
    # Demonstrate playlist operations
    print("\n📋 Current playlist state:")
    print(engine.playlists[rock_playlist])
    
    # Move song from position 0 to position 2
    print("\n↔️ Moving 'Bohemian Rhapsody' from position 0 to position 2...")
    engine.move_song_in_playlist(rock_playlist, 0, 2)
    print(engine.playlists[rock_playlist])
    
    # Reverse the playlist
    print("\n🔄 Reversing playlist order...")
    engine.reverse_playlist(rock_playlist)
    print(engine.playlists[rock_playlist])
    
    # Add song at specific position
    print("\n📌 Adding song at position 1...")
    engine.add_song_to_playlist(rock_playlist, "Paradise City", "Guns N' Roses", 406, position=1)
    print(engine.playlists[rock_playlist])
    
    # Remove song at index 3
    print("\n🗑️ Removing song at index 3...")
    engine.remove_song_from_playlist(rock_playlist, 3)
    print(engine.playlists[rock_playlist])
    
    return engine, rock_playlist, pop_playlist

def demonstrate_playback_history():
    """
    Demonstrate playback history using stack (LIFO).
    
    Features tested:
    - Playing songs (adds to history stack)
    - Undo last play functionality
    - Recent play history
    - Stack-based LIFO behavior
    
    Time Complexity Analysis:
    - play_song: O(1) for stack operations
    - undo_last_play: O(1) stack pop
    - get_recent_plays: O(k) where k is count requested
    """
    print("\n" + "="*60)
    print("⏯️  PLAYBACK HISTORY DEMONSTRATION (Stack - LIFO)")
    print("="*60)
    
    engine = PlayWiseEngine("History Demo Engine")
    playlist_id = engine.create_playlist("Test Playlist")
    
    # Add some songs
    songs = [
        ("Song A", "Artist 1", 200),
        ("Song B", "Artist 2", 180),
        ("Song C", "Artist 3", 220),
        ("Song D", "Artist 4", 190)
    ]
    
    for title, artist, duration in songs:
        engine.add_song_to_playlist(playlist_id, title, artist, duration)
    
    print("\n▶️ Playing songs in sequence...")
    # Play songs in order (0, 1, 2, 3)
    for i in range(4):
        engine.play_song(playlist_id, i)
        time.sleep(0.1)  # Small delay to show timing
    
    print("\n📋 Recent play history (most recent first):")
    recent_plays = engine.get_recent_plays(10)
    for i, song in enumerate(recent_plays):
        played_time = song.last_played.strftime('%H:%M:%S') if song.last_played else "Never"
        print(f"{i+1}. {song.title} by {song.artist} (played: {played_time})")
    
    print("\n⏪ Testing undo functionality...")
    # Undo last 2 plays
    for i in range(2):
        undone_song = engine.undo_last_play()
        if undone_song:
            print(f"Undid: {undone_song.title}")
    
    print("\n📋 History after undo operations:")
    recent_plays = engine.get_recent_plays(10)
    for i, song in enumerate(recent_plays):
        print(f"{i+1}. {song.title} by {song.artist}")
    
    return engine

def demonstrate_song_rating_tree():
    """
    Demonstrate song rating system using Binary Search Tree.
    
    Features tested:
    - Rating songs (1-5 stars)
    - BST insertion and search
    - Finding songs by rating
    - Top-rated songs retrieval
    - Rating distribution analysis
    
    Time Complexity Analysis:
    - rate_song: O(log n) average case BST insertion
    - get_songs_by_rating: O(log n) average case BST search
    - get_top_rated_songs: O(n) in-order traversal
    """
    print("\n" + "="*60)
    print("⭐ SONG RATING TREE DEMONSTRATION (Binary Search Tree)")
    print("="*60)
    
    engine = PlayWiseEngine("Rating Demo Engine")
    playlist_id = engine.create_playlist("Rated Songs")
    
    # Add songs with different qualities for rating
    songs_data = [
        ("Masterpiece Song", "Great Artist", 240),
        ("Average Song", "OK Artist", 200),
        ("Excellent Track", "Amazing Artist", 280),
        ("Poor Song", "Bad Artist", 160),
        ("Good Song", "Decent Artist", 220),
        ("Outstanding Hit", "Legendary Artist", 300),
        ("Mediocre Track", "Average Artist", 180),
        ("Fantastic Song", "Superb Artist", 260)
    ]
    
    song_ids = []
    for title, artist, duration in songs_data:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        song_ids.append(song_id)
    
    # Rate songs with different ratings
    ratings = [5, 3, 5, 2, 4, 5, 3, 4]  # Corresponding to songs above
    
    print("\n⭐ Rating songs...")
    for song_id, rating in zip(song_ids, ratings):
        engine.rate_song(song_id, rating)
    
    print("\n📊 Rating distribution:")
    for rating in range(5, 0, -1):
        songs_with_rating = engine.get_songs_by_rating(rating)
        print(f"{rating} stars: {len(songs_with_rating)} songs")
        for song in songs_with_rating:
            print(f"  - {song.title} by {song.artist}")
    
    print("\n🏆 Top 5 rated songs:")
    top_songs = engine.get_top_rated_songs(5)
    for i, song in enumerate(top_songs):
        print(f"{i+1}. {song.title} by {song.artist} ({song.rating} stars)")
    
    return engine

def demonstrate_song_lookup():
    """
    Demonstrate instant song lookup using HashMap.
    
    Features tested:
    - Adding songs to lookup system
    - O(1) lookup by song ID
    - Title-based search
    - Partial title matching
    - Artist search
    - Metadata caching
    
    Time Complexity Analysis:
    - search_by_id: O(1) average case hash lookup
    - search_by_title: O(1) average case + O(k) result size
    - search_by_partial_title: O(n) linear scan of titles
    - search_by_artist: O(n) linear scan of all songs
    """
    print("\n" + "="*60)
    print("🔍 SONG LOOKUP DEMONSTRATION (HashMap - O(1) Access)")
    print("="*60)
    
    engine = PlayWiseEngine("Lookup Demo Engine")
    playlist_id = engine.create_playlist("Searchable Songs")
    
    # Add diverse songs for search testing
    songs_data = [
        ("Love Song", "Romantic Artist", 200),
        ("Love Ballad", "Another Artist", 240),
        ("Rock Anthem", "Rock Band", 220),
        ("Pop Hit", "Pop Star", 180),
        ("Love Story", "Story Teller", 260),
        ("Dance Track", "DJ Producer", 190),
        ("Classical Piece", "Orchestra", 300)
    ]
    
    song_ids = []
    for title, artist, duration in songs_data:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        song_ids.append(song_id)
    
    print(f"\n🔍 Lookup system statistics:")
    stats = engine.song_lookup.get_statistics()
    print(f"Total songs indexed: {stats['total_songs']}")
    print(f"Unique titles: {stats['unique_titles']}")
    print(f"Cache hit rate: {stats['cache_hit_rate']:.2%}")
    
    # Test exact ID lookup
    print(f"\n🎯 Testing exact ID lookup (O(1))...")
    test_song_id = song_ids[0]
    found_song = engine.search_song_by_id(test_song_id)
    if found_song:
        print(f"Found by ID: {found_song.title} by {found_song.artist}")
    
    # Test exact title search
    print(f"\n📝 Testing exact title search...")
    love_songs = engine.search_songs_by_title("Love Song")
    print(f"Songs with exact title 'Love Song': {len(love_songs)}")
    for song in love_songs:
        print(f"  - {song.title} by {song.artist}")
    
    # Test partial title search
    print(f"\n🔎 Testing partial title search...")
    love_related = engine.search_songs_by_partial_title("love")
    print(f"Songs with 'love' in title: {len(love_related)}")
    for song in love_related:
        print(f"  - {song.title} by {song.artist}")
    
    # Test artist search
    print(f"\n🎤 Testing artist search...")
    artist_songs = engine.search_songs_by_artist("artist")
    print(f"Songs by artists containing 'artist': {len(artist_songs)}")
    for song in artist_songs:
        print(f"  - {song.title} by {song.artist}")
    
    # Test cache performance
    print(f"\n💾 Testing cache performance...")
    start_time = time.time()
    for _ in range(1000):
        engine.search_song_by_id(song_ids[0])
    end_time = time.time()
    
    updated_stats = engine.song_lookup.get_statistics()
    print(f"After 1000 lookups:")
    print(f"Cache hit rate: {updated_stats['cache_hit_rate']:.2%}")
    print(f"Average time per lookup: {(end_time - start_time) * 1000:.3f} ms")
    
    return engine

def demonstrate_sorting_algorithms():
    """
    Demonstrate playlist sorting with multiple algorithms.
    
    Features tested:
    - Merge Sort (stable, O(n log n) guaranteed)
    - Quick Sort (in-place, O(n log n) average)
    - Heap Sort (O(n log n) guaranteed, in-place)
    - Hybrid Sort (adaptive algorithm selection)
    - Multiple sort criteria
    - Performance comparison
    
    Time Complexity Analysis:
    - Merge Sort: O(n log n) time, O(n) space
    - Quick Sort: O(n log n) average, O(n²) worst, O(log n) space
    - Heap Sort: O(n log n) time, O(1) space
    """
    print("\n" + "="*60)
    print("🔄 SORTING ALGORITHMS DEMONSTRATION")
    print("="*60)
    
    engine = PlayWiseEngine("Sorting Demo Engine")
    playlist_id = engine.create_playlist("Sortable Playlist")
    
    # Add songs with varying attributes for sorting
    songs_data = [
        ("Zebra Song", "Alpha Artist", 120),      # Title: Z, Duration: Short
        ("Apple Song", "Zulu Artist", 480),       # Title: A, Duration: Long  
        ("Beta Song", "Charlie Artist", 200),     # Title: B, Duration: Medium
        ("Delta Song", "Bravo Artist", 350),      # Title: D, Duration: Long-ish
        ("Charlie Song", "Delta Artist", 180),    # Title: C, Duration: Medium-short
        ("Echo Song", "Echo Artist", 90),         # Title: E, Duration: Very short
        ("Alpha Song", "Beta Artist", 600)        # Title: A, Duration: Very long
    ]
    
    song_ids = []
    for title, artist, duration in songs_data:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        song_ids.append(song_id)
    
    print("\n📋 Original playlist order:")
    playlist = engine.playlists[playlist_id]
    for i, song in enumerate(playlist.get_songs()):
        print(f"{i+1}. {song.title} - {song.duration}s - {song.artist}")
    
    # Test different sorting criteria and algorithms
    sort_tests = [
        (SortCriteria.TITLE, SortOrder.ASCENDING, "merge"),
        (SortCriteria.DURATION, SortOrder.DESCENDING, "quick"),
        (SortCriteria.ARTIST, SortOrder.ASCENDING, "heap"),
        (SortCriteria.TITLE, SortOrder.DESCENDING, "hybrid")
    ]
    
    for criteria, order, algorithm in sort_tests:
        print(f"\n🔄 Sorting by {criteria.value} ({order.value}) using {algorithm} sort...")
        engine.sort_playlist(playlist_id, criteria, order, algorithm)
        
        print("Result:")
        for i, song in enumerate(playlist.get_songs()):
            if criteria == SortCriteria.TITLE:
                key_value = song.title
            elif criteria == SortCriteria.DURATION:
                key_value = f"{song.duration}s"
            elif criteria == SortCriteria.ARTIST:
                key_value = song.artist
            else:
                key_value = ""
            
            print(f"{i+1}. {song.title} - {key_value}")
    
    # Performance comparison
    print(f"\n📊 Algorithm Performance Comparison:")
    print(f"Testing on {len(songs_data)} songs...")
    
    comparison_results = engine.compare_sort_algorithms(playlist_id, SortCriteria.TITLE)
    
    for algorithm, metrics in comparison_results.items():
        print(f"\n{algorithm}:")
        print(f"  Duration: {metrics['duration_ms']:.2f} ms")
        print(f"  Comparisons: {metrics['comparisons']}")
        print(f"  Swaps: {metrics['swaps']}")
        print(f"  Memory Efficient: {metrics['memory_efficient']}")
        print(f"  Stable: {metrics['stable']}")
    
    return engine

def demonstrate_system_analytics():
    """
    Demonstrate real-time system analytics and dashboard.
    
    Features tested:
    - Real-time statistics collection
    - Dashboard data export
    - Performance metrics
    - System optimization
    - Analytics history
    
    Time Complexity Analysis:
    - get_dashboard_data: O(n) where n is total songs
    - get_system_statistics: O(1) for most metrics
    - optimize_system: O(n) for synchronization
    """
    print("\n" + "="*60)
    print("📊 SYSTEM ANALYTICS DEMONSTRATION (Live Dashboard)")
    print("="*60)
    
    # Create a comprehensive system with all components active
    engine = PlayWiseEngine("Analytics Demo Engine")
    
    # Create multiple playlists with songs
    playlists = []
    for i in range(3):
        playlist_id = engine.create_playlist(f"Playlist {i+1}")
        playlists.append(playlist_id)
        
        # Add songs to each playlist
        for j in range(5):
            engine.add_song_to_playlist(
                playlist_id, 
                f"Song {j+1} in Playlist {i+1}", 
                f"Artist {j+1}", 
                200 + j * 20
            )
    
    # Rate some songs
    all_song_ids = []
    for playlist_id in playlists:
        songs = engine.playlists[playlist_id].get_songs()
        for song in songs:
            all_song_ids.append(song.song_id)
    
    # Rate songs with varying ratings
    for i, song_id in enumerate(all_song_ids[:10]):  # Rate first 10 songs
        rating = (i % 5) + 1  # Ratings 1-5
        engine.rate_song(song_id, rating)
    
    # Simulate some playback activity
    for playlist_id in playlists:
        for i in range(3):  # Play first 3 songs from each playlist
            engine.play_song(playlist_id, i)
            time.sleep(0.05)  # Small delay
    
    # Perform some sorting operations
    engine.sort_playlist(playlists[0], SortCriteria.TITLE, SortOrder.ASCENDING, "merge")
    engine.sort_playlist(playlists[1], SortCriteria.DURATION, SortOrder.DESCENDING, "quick")
    
    print("\n📈 System Statistics:")
    stats = engine.get_system_statistics()
    
    print(f"Engine: {stats['engine_info']['name']}")
    print(f"Uptime: {stats['engine_info']['uptime_seconds']:.1f} seconds")
    print(f"Total Operations: {stats['engine_info']['total_operations']}")
    print(f"Playlists: {stats['playlists']['count']}")
    print(f"Total Songs: {stats['playlists']['total_songs']}")
    print(f"Indexed Songs: {stats['lookup_system']['total_songs']}")
    print(f"Playback History Size: {stats['playback_history']['size']}")
    print(f"Rated Songs: {stats['rating_tree']['total_songs']}")
    
    print("\n📊 Exporting complete dashboard data...")
    dashboard_data = engine.get_dashboard_data()
    
    print("\n🏆 Top 5 Longest Songs:")
    for i, (song, duration) in enumerate(dashboard_data['top_longest_songs']):
        print(f"{i+1}. {song.title} - {duration}s")
    
    print("\n⭐ Rating Distribution:")
    for rating, count in sorted(dashboard_data['rating_distribution'].items(), reverse=True):
        print(f"{rating} stars: {count} songs")
    
    print("\n🎵 Recent Plays:")
    for i, (song, played_time) in enumerate(dashboard_data['recent_plays']):
        print(f"{i+1}. {song.title} by {song.artist}")
    
    print("\n🔧 System Optimization:")
    optimization_results = engine.optimize_system()
    print(f"Cache cleared: {optimization_results['cache_cleared']}")
    print(f"Lookup synced: {optimization_results['lookup_synced']}")
    print(f"Performance improved: {optimization_results['performance_improved']}")
    
    return engine

def main():
    """
    Main demonstration function that showcases all PlayWise components.
    
    This comprehensive demo illustrates:
    1. All required data structures and algorithms
    2. Time and space complexity analysis
    3. Real-world use cases and scenarios
    4. Performance optimization techniques
    5. System integration and synchronization
    """
    print("🎵" * 20)
    print("PLAYWISE MUSIC PLAYLIST MANAGEMENT ENGINE")
    print("Comprehensive Data Structures & Algorithms Demo")
    print("🎵" * 20)
    
    print("\n📋 IMPLEMENTED COMPONENTS:")
    print("1. Playlist Engine - Doubly Linked Lists")
    print("2. Playback History - Stack (LIFO)")
    print("3. Song Rating Tree - Binary Search Tree") 
    print("4. Song Lookup - HashMap (O(1) access)")
    print("5. Sorting Algorithms - Merge/Quick/Heap Sort")
    print("6. System Analytics - Real-time Dashboard")
    print("7. Artist Blocklist - HashSet (O(1) filtering)")
    print("8. Duration Visualizer - Min/Max Heaps")
    
    print("\n🆕 SPECIALIZED FEATURES DEMO AVAILABLE:")
    print("Run 'python specialized_features_demo.py' for detailed demonstration of:")
    print("   - Artist Blocklist System (HashSet implementation)")
    print("   - Play Duration Visualizer (Min/Max Heap + Aggregation)")
    print("   - Integrated filtering and analytics")
    
    try:
        # Run all demonstrations
        demonstrate_playlist_engine()
        demonstrate_playback_history()
        demonstrate_song_rating_tree()
        demonstrate_song_lookup()
        demonstrate_sorting_algorithms()
        demonstrate_system_analytics()
        
        print("\n" + "="*60)
        print("🎉 ALL DEMONSTRATIONS COMPLETED SUCCESSFULLY!")
        print("="*60)
        
        print("\n📊 COMPLEXITY ANALYSIS SUMMARY:")
        print("- Playlist Operations: O(n) for position-based, O(1) for append")
        print("- Playback History: O(1) for stack operations")
        print("- Song Rating BST: O(log n) average, O(n) worst case")
        print("- Song Lookup HashMap: O(1) average case")
        print("- Sorting Algorithms: O(n log n) for all implemented sorts")
        print("- System Analytics: O(n) for comprehensive stats")
        print("- Artist Blocklist: O(1) for block/unblock/check operations")
        print("- Duration Visualizer: O(log n) for add/remove, O(1) for extremes")
        
        print("\n🏗️ ENGINEERING HIGHLIGHTS:")
        print("- Modular architecture with clear separation of concerns")
        print("- Comprehensive error handling and edge case management")
        print("- Performance tracking and optimization features")
        print("- Real-time synchronization between data structures")
        print("- Memory-efficient implementations with space-time trade-offs")
        print("- Extensive documentation with complexity annotations")
        
        print("\n✅ PlayWise Engine is ready for production deployment!")
        
    except Exception as e:
        print(f"\n❌ Error during demonstration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()