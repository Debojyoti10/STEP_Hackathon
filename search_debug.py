#!/usr/bin/env python3
"""
Search Debug Script - Check what's actually in the search index
"""

from playwise_engine import PlayWiseEngine
from demo_data import load_demo_data

def debug_search():
    print("🔍 Search Debug - Loading engine and demo data...")
    
    # Create fresh engine
    engine = PlayWiseEngine("Debug Engine")
    
    # Load demo data
    summary = load_demo_data(engine)
    print(f"✅ Loaded {summary['total_songs']} songs across {summary['playlists_created']} playlists")
    
    # Check what's in playlists vs search index
    total_playlist_songs = sum(len(playlist.get_songs()) for playlist in engine.playlists.values())
    lookup_stats = engine.song_lookup.get_statistics()
    
    print(f"\n📊 Stats Comparison:")
    print(f"   Songs in playlists: {total_playlist_songs}")
    print(f"   Songs in search index: {lookup_stats['total_songs']}")
    print(f"   Unique titles in index: {lookup_stats['unique_titles']}")
    
    # Show all indexed titles
    print(f"\n📋 All indexed titles:")
    for i, title_key in enumerate(engine.song_lookup.title_to_songs.keys()):
        songs = engine.song_lookup.title_to_songs[title_key]
        print(f"   {i+1}. '{title_key}' -> {len(songs)} song(s)")
        for song in songs:
            print(f"      - {song.title} by {song.artist} (ID: {song.song_id[:8]}...)")
    
    # Test specific searches
    test_searches = [
        "bohemian rhapsody",
        "Bohemian Rhapsody", 
        "hotel california",
        "Hotel California",
        "stairway to heaven",
        "billie jean"
    ]
    
    print(f"\n🧪 Testing searches:")
    for search_term in test_searches:
        exact_results = engine.search_songs_by_title(search_term)
        partial_results = engine.search_songs_by_partial_title(search_term)
        print(f"   '{search_term}': {len(exact_results)} exact, {len(partial_results)} partial")
        
        if exact_results:
            for song in exact_results:
                print(f"      ✅ EXACT: {song.title} by {song.artist}")
        if partial_results:
            for song in partial_results:
                print(f"      🔍 PARTIAL: {song.title} by {song.artist}")
    
    # Check what's actually in playlists
    print(f"\n📋 Songs in each playlist:")
    for playlist_name, playlist_id in summary['playlist_details'].items():
        playlist = engine.playlists[playlist_id]
        songs = playlist.get_songs()
        print(f"   {playlist_name}: {len(songs)} songs")
        for song in songs:
            print(f"      - {song.title} by {song.artist}")
            # Check if this song is in search index
            if song.song_id in engine.song_lookup.id_to_song:
                print(f"        ✅ IN SEARCH INDEX")
            else:
                print(f"        ❌ NOT IN SEARCH INDEX")

if __name__ == "__main__":
    debug_search()
