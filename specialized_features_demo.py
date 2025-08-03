"""
PlayWise Specialized Features Demonstration
==========================================

This demonstration showcases the implementation of specialized use cases:

1. Artist Blocklist System (HashSet Implementation)
   - O(1) artist blocking/unblocking operations
   - Automatic filtering during song addition and playback
   - Comprehensive blocklist management and analytics

2. Play Duration Visualizer (Min/Max Heap + Aggregation)
   - Real-time duration analytics using heap data structures
   - Statistical analysis with O(1) access to extremes
   - Comprehensive playlist and global duration insights

Features Demonstrated:
- HashSet membership checking for artist blocklist
- Min/Max heap operations for duration extremes
- Advanced aggregation algorithms for statistics
- Integration with existing playlist management system
- Performance optimization and memory efficiency
"""

from playwise_engine import PlayWiseEngine
from datetime import datetime
import time

def demonstrate_artist_blocklist():
    """
    Demonstrate the Artist Blocklist System using HashSet.
    
    Features tested:
    - Adding/removing artists from blocklist (O(1) operations)
    - Automatic filtering during song addition
    - Automatic filtering during song playback
    - Batch operations for multiple artists
    - Blocklist statistics and analytics
    
    Time Complexity Analysis:
    - block_artist: O(1) - HashSet insertion
    - unblock_artist: O(1) - HashSet deletion
    - is_artist_blocked: O(1) - HashSet membership check
    - Filtering during operations: O(1) - HashSet lookup
    """
    print("\n" + "="*70)
    print("🚫 ARTIST BLOCKLIST DEMONSTRATION (HashSet - O(1) Operations)")
    print("="*70)
    
    engine = PlayWiseEngine("Blocklist Demo Engine")
    playlist_id = engine.create_playlist("Filtered Playlist")
    
    print("\n📝 Adding diverse songs to test filtering...")
    
    # Add songs from various artists (some will be blocked)
    test_songs = [
        ("Great Song", "Good Artist", 240),
        ("Bad Song", "Problematic Artist", 200),
        ("Another Song", "Good Artist", 180),
        ("Offensive Track", "Blocked Artist", 220),
        ("Love Song", "Romantic Artist", 260),
        ("Hate Song", "Problematic Artist", 190),
        ("Classic Hit", "Legendary Artist", 300),
        ("Spam Track", "Spam Artist", 120)
    ]
    
    # Add all songs first (none blocked yet)
    song_ids = []
    for title, artist, duration in test_songs:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        if song_id:
            song_ids.append(song_id)
    
    print(f"\n📊 Initial playlist state:")
    playlist = engine.playlists[playlist_id]
    for i, song in enumerate(playlist.get_songs()):
        print(f"{i+1}. {song.title} by {song.artist}")
    
    print(f"\n🚫 Testing artist blocking functionality...")
    
    # Block specific artists with reasons
    artists_to_block = [
        ("Problematic Artist", "Inappropriate content"),
        ("Blocked Artist", "User preference"),
        ("Spam Artist", "Low quality content")
    ]
    
    for artist, reason in artists_to_block:
        success = engine.block_artist(artist, reason)
        print(f"   {'✅' if success else '⚠️'} Block '{artist}': {reason}")
    
    print(f"\n📋 Current blocklist:")
    blocked_artists = engine.get_blocked_artists()
    for artist_info in blocked_artists:
        print(f"   🚫 {artist_info['name']} - {artist_info['reason']}")
    
    print(f"\n🎵 Testing song addition with blocklist active...")
    
    # Try to add songs from blocked artists
    blocked_attempts = [
        ("New Bad Song", "Problematic Artist", 180),
        ("Another Spam", "Spam Artist", 90),
        ("Good Song 2", "Good Artist", 220)  # This should succeed
    ]
    
    for title, artist, duration in blocked_attempts:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        status = "✅ Added" if song_id else "🚫 Blocked"
        print(f"   {status}: '{title}' by {artist}")
    
    print(f"\n▶️ Testing playback with blocklist active...")
    
    # Try to play songs (some from blocked artists)
    print("   Attempting to play songs from playlist...")
    for i in range(min(5, len(playlist.get_songs()))):
        song = playlist.get_song_at_index(i)
        if song:
            is_blocked = engine.is_artist_blocked(song.artist)
            print(f"   Song {i+1}: {song.title} by {song.artist} - {'🚫 Will be blocked' if is_blocked else '▶️ Will play'}")
            engine.play_song(playlist_id, i)
    
    print(f"\n📈 Blocklist Statistics:")
    stats = engine.get_blocklist_statistics()
    print(f"   Total blocked artists: {stats['total_blocked_artists']}")
    print(f"   Total blocks performed: {stats['total_blocks_performed']}")
    print(f"   Songs filtered: {stats['songs_filtered_count']}")
    print(f"   Memory usage: {stats['memory_usage_bytes']} bytes")
    print(f"   Effectiveness: {stats['blocklist_effectiveness']:.1f}%")
    
    print(f"\n🔧 Testing batch operations...")
    
    # Test batch blocking
    batch_artists = ["Artist A", "Artist B", "Artist C"]
    results = engine.block_multiple_artists(batch_artists, "Batch block test")
    successful = sum(1 for success in results.values() if success)
    print(f"   Batch blocked {successful}/{len(batch_artists)} artists")
    
    print(f"\n✅ Testing unblocking...")
    
    # Unblock one artist
    unblock_success = engine.unblock_artist("Spam Artist")
    print(f"   Unblock 'Spam Artist': {'✅ Success' if unblock_success else '⚠️ Failed'}")
    
    # Try adding song from unblocked artist
    song_id = engine.add_song_to_playlist(playlist_id, "Redeemed Song", "Spam Artist", 150)
    print(f"   Add song from unblocked artist: {'✅ Success' if song_id else '❌ Failed'}")
    
    print(f"\n📋 Final blocklist state:")
    final_blocked = engine.get_blocked_artists()
    print(f"   {len(final_blocked)} artists currently blocked")
    for artist_info in final_blocked:
        blocked_time = artist_info['blocked_at'].strftime('%H:%M:%S') if artist_info['blocked_at'] else 'Unknown'
        print(f"   🚫 {artist_info['name']} (blocked at {blocked_time})")
    
    return engine

def demonstrate_duration_visualizer():
    """
    Demonstrate the Play Duration Visualizer using Min/Max Heaps.
    
    Features tested:
    - Real-time duration tracking with heap operations
    - Statistical analysis (total, average, median, std dev)
    - Finding shortest/longest songs (O(1) heap operations)
    - Duration distribution analysis
    - Performance optimization and memory efficiency
    
    Time Complexity Analysis:
    - add_song: O(log n) - heap insertion
    - get_shortest/longest_song: O(1) - heap peek
    - calculate_statistics: O(1) for cached, O(n log n) for full recalc
    - duration_distribution: O(n) for categorization
    """
    print("\n" + "="*70)
    print("📊 DURATION VISUALIZER DEMONSTRATION (Min/Max Heaps + Aggregation)")
    print("="*70)
    
    engine = PlayWiseEngine("Duration Demo Engine")
    
    # Create multiple playlists with songs of varying durations
    playlists_data = [
        ("Short Songs", [
            ("Quick Track 1", "Fast Artist", 45),
            ("Short Intro", "Brief Band", 30),
            ("Quick Beat", "Speedy Singer", 60),
            ("Fast Song", "Rush Artist", 90),
            ("Brief Melody", "Quick Quartet", 75)
        ]),
        ("Medium Songs", [
            ("Standard Song", "Normal Artist", 210),
            ("Regular Track", "Average Band", 240),
            ("Typical Tune", "Standard Singer", 180),
            ("Common Song", "Usual Artist", 200),
            ("Normal Beat", "Regular Band", 220)
        ]),
        ("Long Songs", [
            ("Epic Journey", "Progressive Band", 720),
            ("Extended Mix", "DJ Producer", 480),
            ("Long Ballad", "Emotional Artist", 360),
            ("Marathon Song", "Endurance Band", 600),
            ("Extended Version", "Remix Artist", 540)
        ])
    ]
    
    playlist_ids = []
    
    print(f"\n📝 Creating playlists with diverse song durations...")
    
    for playlist_name, songs in playlists_data:
        playlist_id = engine.create_playlist(playlist_name)
        playlist_ids.append(playlist_id)
        
        print(f"\n   Adding songs to '{playlist_name}':")
        for title, artist, duration in songs:
            song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
            print(f"      🎵 {title} - {duration}s ({duration//60}:{duration%60:02d})")
    
    print(f"\n📊 Individual Playlist Analysis:")
    
    for playlist_id in playlist_ids:
        summary = engine.get_playlist_duration_summary(playlist_id)
        if summary:
            print(f"\n   📋 {summary['playlist_name']}:")
            print(f"      Total Duration: {summary['total_duration_formatted']}")
            print(f"      Song Count: {summary['song_count']}")
            print(f"      Average: {summary['average_duration']:.1f}s")
            
            if summary['shortest_song']:
                shortest = summary['shortest_song']
                print(f"      Shortest: {shortest['title']} ({shortest['duration']}s)")
            
            if summary['longest_song']:
                longest = summary['longest_song']
                print(f"      Longest: {longest['title']} ({longest['duration']}s)")
            
            print(f"      Median: {summary['median_duration']:.1f}s")
            print(f"      Std Dev: {summary['standard_deviation']:.1f}s")
    
    print(f"\n🌍 Global Duration Analysis:")
    
    global_summary = engine.get_global_duration_summary()
    print(f"   📈 Overall Statistics:")
    print(f"      Total Duration: {global_summary['total_duration_formatted']}")
    print(f"      Total Songs: {global_summary['song_count']}")
    print(f"      Average Duration: {global_summary['average_duration']:.1f}s")
    print(f"      Median Duration: {global_summary['median_duration']:.1f}s")
    print(f"      Standard Deviation: {global_summary['standard_deviation']:.1f}s")
    
    if global_summary['shortest_song']:
        shortest = global_summary['shortest_song']
        print(f"      🏃 Shortest Song: {shortest['title']} ({shortest['duration']}s)")
    
    if global_summary['longest_song']:
        longest = global_summary['longest_song']
        print(f"      🐌 Longest Song: {longest['title']} ({longest['duration']}s)")
    
    print(f"\n🏆 Top 5 Extremes:")
    
    print(f"   ⚡ Shortest Songs:")
    for i, song in enumerate(global_summary['top_shortest_songs'], 1):
        print(f"      {i}. {song['title']} - {song['duration']}s")
    
    print(f"   🎭 Longest Songs:")
    for i, song in enumerate(global_summary['top_longest_songs'], 1):
        print(f"      {i}. {song['title']} - {song['duration']}s ({song['duration']//60}:{song['duration']%60:02d})")
    
    print(f"\n📊 Duration Distribution Analysis:")
    
    distribution = global_summary['duration_distribution']
    print(f"   Distribution across {len(distribution)} buckets:")
    for duration_range, count in distribution.items():
        bar = "█" * (count * 3)  # Simple bar chart
        print(f"      {duration_range:<12} | {count:2d} songs {bar}")
    
    print(f"\n🔍 Advanced Duration Queries:")
    
    # Find songs in specific duration ranges
    ranges = [
        (0, 60, "Very Short (< 1 min)"),
        (60, 180, "Short (1-3 min)"),
        (180, 300, "Medium (3-5 min)"),
        (300, 600, "Long (5-10 min)"),
        (600, 9999, "Very Long (> 10 min)")
    ]
    
    for min_dur, max_dur, label in ranges:
        songs_in_range = engine.find_songs_by_duration_range(min_dur, max_dur)
        if songs_in_range:
            print(f"   {label}: {len(songs_in_range)} songs")
            for song_info in songs_in_range[:3]:  # Show first 3
                song = song_info['song']
                print(f"      - {song['title']} ({song['duration']}s) in '{song_info['playlist']}'")
            if len(songs_in_range) > 3:
                print(f"      ... and {len(songs_in_range) - 3} more")
    
    print(f"\n📈 Performance Metrics:")
    
    perf_metrics = global_summary['performance_metrics']
    print(f"   Total Operations: {perf_metrics['total_operations']}")
    print(f"   Songs Tracked: {perf_metrics['songs_tracked']}")
    print(f"   Heap Efficiency: {perf_metrics['heap_efficiency']:.2%}")
    print(f"   Memory Efficiency: {perf_metrics['memory_efficiency']:.2%}")
    print(f"   Removed Songs Pending: {perf_metrics['removed_songs_pending']}")
    
    print(f"\n🔧 Testing Performance Optimization:")
    
    # Add some songs then remove them to create heap pollution
    temp_playlist = engine.create_playlist("Temp Playlist")
    temp_song_ids = []
    
    for i in range(10):
        song_id = engine.add_song_to_playlist(temp_playlist, f"Temp Song {i}", "Temp Artist", 150 + i * 10)
        if song_id:
            temp_song_ids.append(song_id)
    
    # Remove half of them
    for i in range(5):
        engine.remove_song_from_playlist(temp_playlist, 0)
    
    print(f"   Heap pollution created (removed 5 songs)")
    
    # Check performance before optimization
    before_metrics = engine.duration_visualizer.get_performance_metrics()
    print(f"   Before optimization - Heap efficiency: {before_metrics['heap_efficiency']:.2%}")
    
    # Optimize
    optimization_results = engine.optimize_duration_tracking()
    print(f"   Optimization performed:")
    print(f"      Removed entries cleaned: {optimization_results['removed_entries_cleaned']}")
    print(f"      Heap efficiency improvement: {optimization_results['heap_efficiency_after']:.2%}")
    print(f"      Memory efficiency improvement: {optimization_results['memory_efficiency_improvement']:.2%}")
    
    print(f"\n📋 Playlist Duration Comparison:")
    
    comparison = engine.get_playlist_duration_comparison()
    print(f"   Ranking by total duration:")
    for i, playlist_data in enumerate(comparison, 1):
        print(f"      {i}. {playlist_data['playlist_name']}: {playlist_data['total_duration_formatted']} ({playlist_data['song_count']} songs)")
    
    return engine

def demonstrate_integrated_features():
    """
    Demonstrate how specialized features integrate with existing system.
    
    Shows the seamless integration of artist blocklist and duration visualizer
    with the existing playlist management, playback history, rating system,
    and sorting algorithms.
    """
    print("\n" + "="*70)
    print("🔗 INTEGRATED FEATURES DEMONSTRATION")
    print("="*70)
    
    engine = PlayWiseEngine("Integration Demo Engine")
    
    print(f"\n🎯 Creating comprehensive test scenario...")
    
    # Create a playlist with diverse content
    playlist_id = engine.create_playlist("Integration Test Playlist")
    
    # Add songs from different artists with varying durations and qualities
    test_songs = [
        ("Masterpiece", "Excellent Artist", 245, 5),
        ("Decent Track", "Good Artist", 180, 4),
        ("Problematic Song", "Bad Artist", 200, 2),
        ("Epic Journey", "Progressive Band", 480, 5),
        ("Quick Hit", "Pop Star", 75, 3),
        ("Offensive Content", "Toxic Artist", 220, 1),
        ("Beautiful Ballad", "Romantic Singer", 320, 5),
        ("Spam Track", "Low Quality Artist", 45, 1)
    ]
    
    song_ids = []
    for title, artist, duration, rating in test_songs:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        if song_id:
            song_ids.append((song_id, rating))
    
    print(f"   Added {len(song_ids)} songs to playlist")
    
    # Rate the songs
    print(f"\n⭐ Rating songs for quality analysis...")
    for song_id, rating in song_ids:
        engine.rate_song(song_id, rating)
    
    # Get initial analytics
    print(f"\n📊 Initial System State:")
    duration_summary = engine.get_playlist_duration_summary(playlist_id)
    if duration_summary:
        print(f"   Playlist Duration: {duration_summary['total_duration_formatted']}")
        print(f"   Average Duration: {duration_summary['average_duration']:.1f}s")
        if duration_summary['shortest_song']:
            print(f"   Shortest Song: {duration_summary['shortest_song']['title']}")
        if duration_summary['longest_song']:
            print(f"   Longest Song: {duration_summary['longest_song']['title']}")
    
    # Show top-rated songs
    top_rated = engine.get_top_rated_songs(3)
    print(f"\n🏆 Top 3 Rated Songs:")
    for i, song in enumerate(top_rated, 1):
        print(f"   {i}. {song.title} by {song.artist} ({song.rating} stars, {song.duration}s)")
    
    # Now demonstrate blocking low-quality artists
    print(f"\n🚫 Implementing content filtering...")
    
    # Block artists with poor content
    artists_to_block = [
        ("Bad Artist", "Poor content quality"),
        ("Toxic Artist", "Inappropriate content"),
        ("Low Quality Artist", "Spam content")
    ]
    
    for artist, reason in artists_to_block:
        engine.block_artist(artist, reason)
    
    # Try to add new songs from blocked artists
    print(f"\n🧪 Testing integrated filtering...")
    blocked_attempts = [
        ("New Bad Song", "Bad Artist", 190),
        ("Another Toxic Track", "Toxic Artist", 210),
        ("Quality Song", "Excellent Artist", 260)  # Should succeed
    ]
    
    added_count = 0
    for title, artist, duration in blocked_attempts:
        song_id = engine.add_song_to_playlist(playlist_id, title, artist, duration)
        if song_id:
            added_count += 1
    
    print(f"   Added {added_count}/{len(blocked_attempts)} songs (others blocked)")
    
    # Test playback with filtering
    print(f"\n▶️ Testing playback with integrated filtering...")
    
    successful_plays = 0
    total_attempts = min(8, len(engine.playlists[playlist_id].get_songs()))
    
    for i in range(total_attempts):
        if engine.play_song(playlist_id, i):
            successful_plays += 1
    
    print(f"   Successfully played {successful_plays}/{total_attempts} songs")
    
    # Show updated analytics
    print(f"\n📈 Updated Duration Analytics (after filtering):")
    updated_summary = engine.get_playlist_duration_summary(playlist_id)
    if updated_summary:
        print(f"   New Total Duration: {updated_summary['total_duration_formatted']}")
        print(f"   Songs in Playlist: {updated_summary['song_count']}")
        print(f"   Updated Average: {updated_summary['average_duration']:.1f}s")
    
    # Sort playlist by rating to show quality content first
    print(f"\n🔄 Sorting by rating to prioritize quality content...")
    from playlist_sorter import SortCriteria, SortOrder
    engine.sort_playlist(playlist_id, SortCriteria.RATING, SortOrder.DESCENDING, "merge")
    
    # Show final playlist state
    print(f"\n📋 Final Playlist (sorted by rating, filtered by blocklist):")
    playlist = engine.playlists[playlist_id]
    for i, song in enumerate(playlist.get_songs(), 1):
        rating_stars = "⭐" * song.rating if song.rating else "⭐" * 3
        duration_formatted = f"{song.duration//60}:{song.duration%60:02d}"
        print(f"   {i}. {song.title} by {song.artist} - {rating_stars} ({duration_formatted})")
    
    # Export comprehensive analytics
    print(f"\n📤 Exporting Specialized Analytics...")
    analytics = engine.export_specialized_analytics()
    
    print(f"   📊 System Summary:")
    print(f"      Blocked Artists: {analytics['blocklist_analytics']['total_blocked']}")
    print(f"      Songs Filtered: {analytics['blocklist_analytics']['statistics']['songs_filtered_count']}")
    print(f"      Total Duration Tracked: {analytics['duration_analytics']['global_summary']['total_duration_formatted']}")
    print(f"      Engine Uptime: {analytics['system_integration']['engine_uptime']:.1f}s")
    print(f"      Total Operations: {analytics['system_integration']['total_operations']}")
    
    return engine

def main():
    """
    Main demonstration function for specialized features.
    """
    print("🎵" * 24)
    print("PLAYWISE SPECIALIZED FEATURES DEMONSTRATION")
    print("Advanced Data Structures & Algorithms Implementation")
    print("🎵" * 24)
    
    print("\n📋 SPECIALIZED FEATURES IMPLEMENTED:")
    print("1. Artist Blocklist System - HashSet with O(1) operations")
    print("2. Play Duration Visualizer - Min/Max Heaps with aggregation")
    print("3. Integrated filtering and analytics across all systems")
    
    try:
        # Run specialized feature demonstrations
        print("\n" + "🚀" * 5 + " STARTING DEMONSTRATIONS " + "🚀" * 5)
        
        demonstrate_artist_blocklist()
        demonstrate_duration_visualizer()
        demonstrate_integrated_features()
        
        print("\n" + "="*70)
        print("🎉 ALL SPECIALIZED FEATURES DEMONSTRATED SUCCESSFULLY!")
        print("="*70)
        
        print("\n📊 COMPLEXITY ANALYSIS SUMMARY:")
        print("🚫 Artist Blocklist (HashSet):")
        print("   - Block/Unblock Artist: O(1)")
        print("   - Check if Blocked: O(1)")
        print("   - Batch Operations: O(k) where k is number of artists")
        print("   - Memory Usage: O(n) where n is blocked artists")
        
        print("\n📊 Duration Visualizer (Min/Max Heaps):")
        print("   - Add/Remove Song: O(log n)")
        print("   - Get Shortest/Longest: O(1)")
        print("   - Calculate Statistics: O(1) cached, O(n log n) full recalc")
        print("   - Duration Distribution: O(n)")
        print("   - Memory Usage: O(n) where n is tracked songs")
        
        print("\n🏗️ INTEGRATION HIGHLIGHTS:")
        print("- Seamless integration with existing playlist management")
        print("- Automatic filtering during song addition and playback")
        print("- Real-time analytics with performance optimization")
        print("- Comprehensive error handling and edge case management")
        print("- Memory-efficient implementations with lazy deletion")
        print("- Extensive documentation with complexity annotations")
        
        print("\n✅ Specialized features are production-ready!")
        
    except Exception as e:
        print(f"\n❌ Error during specialized features demonstration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
