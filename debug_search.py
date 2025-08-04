#!/usr/bin/env python3
"""
Debug script to test search functionality
"""

from playwise_engine import PlayWiseEngine
from demo_data import load_demo_data

# Create engine and load demo data
engine = PlayWiseEngine("Debug Engine")
print("Loading demo data...")
summary = load_demo_data(engine)

print(f"\nDemo data summary:")
print(f"- Playlists: {summary['playlists_created']}")
print(f"- Total songs: {summary['total_songs']}")

# Check if songs are in lookup system
lookup_stats = engine.song_lookup.get_statistics()
print(f"\nLookup system stats:")
print(f"- Total indexed songs: {lookup_stats['total_songs']}")
print(f"- Unique titles: {lookup_stats['unique_titles']}")

# Test specific search
print(f"\n🔍 Testing search for 'Hotel California':")
results = engine.search_songs_by_title("Hotel California")
print(f"Exact search results: {len(results)} songs found")
for song in results:
    print(f"  - {song.title} by {song.artist}")

print(f"\n🔍 Testing partial search for 'Hotel':")
results = engine.search_songs_by_partial_title("Hotel")
print(f"Partial search results: {len(results)} songs found")
for song in results:
    print(f"  - {song.title} by {song.artist}")

print(f"\n🔍 Testing partial search for 'California':")
results = engine.search_songs_by_partial_title("California")
print(f"Partial search results: {len(results)} songs found")
for song in results:
    print(f"  - {song.title} by {song.artist}")

# List all songs in title index
print(f"\n📋 All titles in lookup system:")
for title_key in engine.song_lookup.title_to_songs.keys():
    songs = engine.song_lookup.title_to_songs[title_key]
    print(f"  - '{title_key}' -> {len(songs)} song(s)")
    for song in songs:
        print(f"    * {song.title} by {song.artist}")
