#!/usr/bin/env python3
"""
Debug script to test song loading and search indexing
"""

from playwise_engine import PlayWiseEngine
from demo_data import load_demo_data

# Create engine and load demo data
engine = PlayWiseEngine("Debug Engine")
print("🚀 Starting debug...")

# Check initial state
print(f"Initial state:")
print(f"- Playlists: {len(engine.playlists)}")
print(f"- Lookup songs: {len(engine.song_lookup.id_to_song)}")
print(f"- Title index: {len(engine.song_lookup.title_to_songs)}")

# Load demo data
print(f"\n📥 Loading demo data...")
summary = load_demo_data(engine)

# Check after loading
print(f"\nAfter loading demo data:")
print(f"- Playlists: {len(engine.playlists)}")
print(f"- Lookup songs: {len(engine.song_lookup.id_to_song)}")
print(f"- Title index: {len(engine.song_lookup.title_to_songs)}")

# Count songs in playlists manually
total_playlist_songs = 0
for playlist_id, playlist in engine.playlists.items():
    songs = playlist.get_songs()
    print(f"- Playlist '{playlist.name}': {len(songs)} songs")
    total_playlist_songs += len(songs)

print(f"\nTotal songs in playlists: {total_playlist_songs}")

# List all indexed titles
print(f"\n📋 Indexed titles:")
for i, title_key in enumerate(engine.song_lookup.title_to_songs.keys()):
    if i < 10:  # Show first 10
        songs = engine.song_lookup.title_to_songs[title_key]
        print(f"  {i+1}. '{title_key}' -> {len(songs)} song(s)")
    elif i == 10:
        print(f"  ... and {len(engine.song_lookup.title_to_songs) - 10} more")

# Test search for Bohemian Rhapsody
print(f"\n🔍 Testing search for 'Bohemian Rhapsody':")
results = engine.search_songs_by_title("Bohemian Rhapsody")
print(f"- Exact search: {len(results)} results")
for song in results:
    print(f"  * {song.title} by {song.artist}")

# Test lowercase
print(f"\n🔍 Testing search for 'bohemian rhapsody' (lowercase):")
results = engine.search_songs_by_title("bohemian rhapsody")
print(f"- Exact search: {len(results)} results")
for song in results:
    print(f"  * {song.title} by {song.artist}")

# Check if bohemian rhapsody is in title index
normalized_title = "bohemian rhapsody"
print(f"\n🔍 Is '{normalized_title}' in title index? {normalized_title in engine.song_lookup.title_to_songs}")

# List some actual songs from playlists
print(f"\n🎵 Sample songs from first playlist:")
if engine.playlists:
    first_playlist = list(engine.playlists.values())[0]
    songs = first_playlist.get_songs()
    for i, song in enumerate(songs[:5]):
        print(f"  {i+1}. '{song.title}' by {song.artist} (ID: {song.song_id[:8]}...)")
        # Check if this song is in lookup
        in_lookup = song.song_id in engine.song_lookup.id_to_song
        print(f"      In lookup: {in_lookup}")
