"""
PlayWise Demo Data Loader
========================

Utility module to load sample data into the PlayWise engine for demonstration purposes.
This helps users quickly get started with the application without manually entering data.

Usage:
    from demo_data import load_demo_data
    load_demo_data(engine)
"""

from playwise_engine import PlayWiseEngine
from config import get_sample_songs
import random

def load_sample_playlists(engine: PlayWiseEngine) -> dict:
    """
    Load sample playlists with demo songs.
    
    Args:
        engine: PlayWise engine instance
        
    Returns:
        Dictionary mapping playlist names to IDs
    """
    sample_songs = get_sample_songs()
    
    # Define playlist themes with associated songs
    playlist_themes = {
        "🎸 Classic Rock Hits": [
            {"title": "Bohemian Rhapsody", "artist": "Queen", "duration": 355},
            {"title": "Stairway to Heaven", "artist": "Led Zeppelin", "duration": 482},
            {"title": "Hotel California", "artist": "Eagles", "duration": 391},
            {"title": "Sweet Child O' Mine", "artist": "Guns N' Roses", "duration": 356},
            {"title": "Purple Haze", "artist": "Jimi Hendrix", "duration": 169}
        ],
        "🕺 80s Dance Party": [
            {"title": "Billie Jean", "artist": "Michael Jackson", "duration": 294},
            {"title": "Take On Me", "artist": "a-ha", "duration": 225},
            {"title": "Don't Stop Believin'", "artist": "Journey", "duration": 251},
            {"title": "Livin' on a Prayer", "artist": "Bon Jovi", "duration": 249},
            {"title": "Sweet Dreams", "artist": "Eurythmics", "duration": 216}
        ],
        "🎵 Chill Vibes": [
            {"title": "Imagine", "artist": "John Lennon", "duration": 183},
            {"title": "The Sound of Silence", "artist": "Simon & Garfunkel", "duration": 200},
            {"title": "Mad World", "artist": "Gary Jules", "duration": 187},
            {"title": "Hallelujah", "artist": "Jeff Buckley", "duration": 367},
            {"title": "Breathe Me", "artist": "Sia", "duration": 273}
        ],
        "💪 Workout Mix": [
            {"title": "Eye of the Tiger", "artist": "Survivor", "duration": 245},
            {"title": "We Will Rock You", "artist": "Queen", "duration": 122},
            {"title": "Thunder", "artist": "Imagine Dragons", "duration": 187},
            {"title": "Stronger", "artist": "Kanye West", "duration": 311},
            {"title": "Till I Collapse", "artist": "Eminem", "duration": 297}
        ],
        "📚 Study Focus": [
            {"title": "Weightless", "artist": "Marconi Union", "duration": 485},
            {"title": "Clair de Lune", "artist": "Claude Debussy", "duration": 300},
            {"title": "River Flows in You", "artist": "Yiruma", "duration": 210},
            {"title": "Gymnopédie No. 1", "artist": "Erik Satie", "duration": 213},
            {"title": "The Blue Notebooks", "artist": "Max Richter", "duration": 298}
        ]
    }
    
    created_playlists = {}
    
    print("🎵 Loading demo playlists...")
    
    for playlist_name, songs in playlist_themes.items():
        # Create playlist
        playlist_id = engine.create_playlist(playlist_name)
        created_playlists[playlist_name] = playlist_id
        
        # Add songs to playlist
        for song_data in songs:
            engine.add_song_to_playlist(
                playlist_id,
                song_data["title"],
                song_data["artist"],
                song_data["duration"]
            )
        
        print(f"   ✅ Created '{playlist_name}' with {len(songs)} songs")
    
    return created_playlists

def add_sample_ratings(engine: PlayWiseEngine) -> int:
    """
    Add random ratings to some songs for demo purposes.
    
    Args:
        engine: PlayWise engine instance
        
    Returns:
        Number of songs rated
    """
    # Get all songs from all playlists
    all_songs = []
    for playlist in engine.playlists.values():
        all_songs.extend(playlist.get_songs())
    
    if not all_songs:
        return 0
    
    # Rate about 70% of songs randomly
    songs_to_rate = random.sample(all_songs, min(len(all_songs), int(len(all_songs) * 0.7)))
    rated_count = 0
    
    print("⭐ Adding sample ratings...")
    
    for song in songs_to_rate:
        # Generate weighted random rating (favor higher ratings)
        rating = random.choices([1, 2, 3, 4, 5], weights=[5, 10, 20, 35, 30])[0]
        
        if engine.rate_song(song.song_id, rating):
            rated_count += 1
    
    print(f"   ✅ Added ratings to {rated_count} songs")
    return rated_count

def simulate_playback_history(engine: PlayWiseEngine) -> int:
    """
    Simulate some playback history for demo purposes.
    
    Args:
        engine: PlayWise engine instance
        
    Returns:
        Number of plays simulated
    """
    # Get all songs
    all_songs = []
    for playlist_id, playlist in engine.playlists.items():
        songs = playlist.get_songs()
        all_songs.extend([(playlist_id, i, song) for i, song in enumerate(songs)])
    
    if not all_songs:
        return 0
    
    # Simulate 15-25 random plays
    num_plays = random.randint(15, 25)
    plays_count = 0
    
    print("⏯️ Simulating playback history...")
    
    for _ in range(num_plays):
        # Pick random song
        playlist_id, song_index, song = random.choice(all_songs)
        
        if engine.play_song(playlist_id, song_index):
            plays_count += 1
    
    print(f"   ✅ Simulated {plays_count} song plays")
    return plays_count

def add_sample_blocked_artists(engine: PlayWiseEngine) -> int:
    """
    Add some sample blocked artists for demo purposes.
    
    Args:
        engine: PlayWise engine instance
        
    Returns:
        Number of artists blocked
    """
    sample_blocked_artists = [
        ("Demo Blocked Artist 1", "Example of content filtering"),
        ("Demo Blocked Artist 2", "Demonstration purposes"),
        ("Test Artist Block", "Testing blocklist functionality")
    ]
    
    blocked_count = 0
    
    print("🚫 Adding sample blocked artists...")
    
    for artist_name, reason in sample_blocked_artists:
        if engine.block_artist(artist_name, reason):
            blocked_count += 1
    
    print(f"   ✅ Blocked {blocked_count} artists")
    return blocked_count

def reindex_all_songs(engine: PlayWiseEngine) -> int:
    """
    Reindex all songs from all playlists to ensure they're searchable.
    
    Args:
        engine: PlayWise engine instance
        
    Returns:
        Number of songs successfully indexed
    """
    print("🔍 Reindexing all songs for search...")
    
    # Clear the existing lookup index
    engine.song_lookup.clear()
    
    # Collect all songs from all playlists
    all_songs = []
    for playlist_id, playlist in engine.playlists.items():
        songs = playlist.get_songs()
        all_songs.extend(songs)
        print(f"   📋 Playlist '{playlist.name}': {len(songs)} songs")
    
    # Add each song to the lookup index
    indexed_count = 0
    for song in all_songs:
        if engine.song_lookup.add_song(song):
            indexed_count += 1
        else:
            print(f"   ⚠️ Failed to index: {song.title}")
    
    print(f"   ✅ Successfully indexed {indexed_count}/{len(all_songs)} songs")
    return indexed_count

def load_demo_data(engine: PlayWiseEngine) -> dict:
    """
    Load complete demo data into the PlayWise engine.
    
    Args:
        engine: PlayWise engine instance
        
    Returns:
        Dictionary with summary of loaded data
    """
    print("🚀 Loading PlayWise demo data...")
    print("=" * 50)
    
    # Load playlists and songs
    playlists = load_sample_playlists(engine)
    
    # Add ratings
    rated_songs = add_sample_ratings(engine)
    
    # Simulate playback history
    plays_simulated = simulate_playback_history(engine)
    
    # Add blocked artists
    blocked_artists = add_sample_blocked_artists(engine)
    
    # Ensure all songs are properly indexed in the search system
    indexed_songs = reindex_all_songs(engine)
    
    # Summary
    total_songs = sum(len(playlist.get_songs()) for playlist in engine.playlists.values())
    
    summary = {
        "playlists_created": len(playlists),
        "total_songs": total_songs,
        "indexed_songs": indexed_songs,
        "songs_rated": rated_songs,
        "plays_simulated": plays_simulated,
        "artists_blocked": blocked_artists,
        "playlist_details": playlists
    }
    
    print("=" * 50)
    print("✅ Demo data loaded successfully!")
    print(f"📋 Playlists: {summary['playlists_created']}")
    print(f"🎵 Songs: {summary['total_songs']}")
    print(f"🔍 Indexed: {summary['indexed_songs']}")
    print(f"⭐ Rated Songs: {summary['songs_rated']}")
    print(f"⏯️ Play History: {summary['plays_simulated']} plays")
    print(f"🚫 Blocked Artists: {summary['artists_blocked']}")
    print()
    
    return summary

def create_demo_engine() -> PlayWiseEngine:
    """
    Create a new PlayWise engine with demo data pre-loaded.
    
    Returns:
        PlayWise engine instance with demo data
    """
    engine = PlayWiseEngine("PlayWise Demo Engine")
    load_demo_data(engine)
    return engine

def reset_and_reload_demo(engine: PlayWiseEngine) -> dict:
    """
    Reset the engine and reload demo data.
    
    Args:
        engine: PlayWise engine instance to reset
        
    Returns:
        Summary of reloaded data
    """
    print("🔄 Resetting and reloading demo data...")
    
    # Clear existing data
    engine.playlists.clear()
    engine.current_playlist_id = None
    engine.playback_history = type(engine.playback_history)(max_history=100)
    engine.rating_tree = type(engine.rating_tree)()
    engine.song_lookup = type(engine.song_lookup)()
    engine.artist_blocklist = type(engine.artist_blocklist)()
    engine.duration_visualizer = type(engine.duration_visualizer)()
    
    # Reload demo data
    return load_demo_data(engine)

# Quick access functions for specific demo scenarios

def load_minimal_demo(engine: PlayWiseEngine) -> dict:
    """Load minimal demo data for quick testing."""
    print("🎵 Loading minimal demo data...")
    
    # Create one small playlist
    playlist_id = engine.create_playlist("Demo Playlist")
    
    sample_songs = [
        {"title": "Demo Song 1", "artist": "Demo Artist 1", "duration": 180},
        {"title": "Demo Song 2", "artist": "Demo Artist 2", "duration": 240},
        {"title": "Demo Song 3", "artist": "Demo Artist 1", "duration": 200}
    ]
    
    for song in sample_songs:
        engine.add_song_to_playlist(playlist_id, song["title"], song["artist"], song["duration"])
    
    # Add one rating
    songs = engine.playlists[playlist_id].get_songs()
    if songs:
        engine.rate_song(songs[0].song_id, 5)
    
    print("✅ Minimal demo data loaded!")
    return {"playlists": 1, "songs": len(sample_songs), "ratings": 1}

def load_performance_test_data(engine: PlayWiseEngine, num_songs: int = 100) -> dict:
    """Load data optimized for performance testing."""
    print(f"⚡ Loading performance test data ({num_songs} songs)...")
    
    playlist_id = engine.create_playlist("Performance Test Playlist")
    
    for i in range(num_songs):
        engine.add_song_to_playlist(
            playlist_id,
            f"Test Song {i+1}",
            f"Test Artist {(i % 10) + 1}",
            random.randint(120, 480)
        )
    
    print(f"✅ Performance test data loaded! ({num_songs} songs)")
    return {"songs": num_songs, "playlist_id": playlist_id}
