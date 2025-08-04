"""
PlayWise System Diagnostics and Issue Detection
==============================================

This script checks for common issues and potential problems in the PlayWise system.
Run this to diagnose any issues before launching the Streamlit app.
"""

import sys
import traceback
from datetime import datetime

def test_imports():
    """Test all module imports."""
    print("🔍 Testing imports...")
    
    issues = []
    
    try:
        # Core engine
        from playwise_engine import PlayWiseEngine
        print("  ✅ PlayWise Engine imports OK")
    except Exception as e:
        issues.append(f"PlayWise Engine import failed: {e}")
        print(f"  ❌ PlayWise Engine import failed: {e}")
    
    try:
        # Demo data
        from demo_data import load_demo_data, create_demo_engine
        print("  ✅ Demo data imports OK")  
    except Exception as e:
        issues.append(f"Demo data import failed: {e}")
        print(f"  ❌ Demo data import failed: {e}")
    
    try:
        # Configuration
        from config import APP_CONFIG, FEATURES
        print("  ✅ Configuration imports OK")
    except Exception as e:
        issues.append(f"Configuration import failed: {e}")
        print(f"  ❌ Configuration import failed: {e}")
    
    try:
        # Streamlit dependencies
        import streamlit as st
        import pandas as pd
        import plotly.express as px
        print("  ✅ Streamlit dependencies OK")
    except Exception as e:
        issues.append(f"Streamlit dependencies failed: {e}")
        print(f"  ❌ Streamlit dependencies failed: {e}")
    
    return issues

def test_engine_functionality():
    """Test basic engine functionality."""
    print("\n🔧 Testing engine functionality...")
    
    issues = []
    
    try:
        from playwise_engine import PlayWiseEngine
        
        # Create engine
        engine = PlayWiseEngine("Test Engine")
        print("  ✅ Engine creation OK")
        
        # Create playlist
        playlist_id = engine.create_playlist("Test Playlist")
        if playlist_id:
            print("  ✅ Playlist creation OK")
        else:
            issues.append("Playlist creation failed")
            print("  ❌ Playlist creation failed")
        
        # Add song
        song_id = engine.add_song_to_playlist(playlist_id, "Test Song", "Test Artist", 180)
        if song_id:
            print("  ✅ Song addition OK")
        else:
            issues.append("Song addition failed")
            print("  ❌ Song addition failed")
        
        # Test search
        results = engine.search_songs_by_title("Test Song")
        if results:
            print("  ✅ Song search OK")
        else:
            issues.append("Song search failed")
            print("  ❌ Song search failed")
        
        # Test rating
        if song_id:  # Only test rating if song was successfully added
            success = engine.rate_song(song_id, 5)
            if success:
                print("  ✅ Song rating OK")
            else:
                issues.append("Song rating failed")
                print("  ❌ Song rating failed")
        else:
            issues.append("Cannot test rating - song addition failed")
            print("  ❌ Cannot test rating - song addition failed")
        
        # Test blocklist
        success = engine.block_artist("Test Blocked Artist")
        if success:
            print("  ✅ Artist blocking OK")
        else:
            issues.append("Artist blocking failed")
            print("  ❌ Artist blocking failed")
        
    except Exception as e:
        issues.append(f"Engine functionality test failed: {e}")
        print(f"  ❌ Engine functionality test failed: {e}")
        traceback.print_exc()
    
    return issues

def test_demo_data():
    """Test demo data loading."""
    print("\n📦 Testing demo data...")
    
    issues = []
    
    try:
        from playwise_engine import PlayWiseEngine
        from demo_data import load_demo_data
        
        engine = PlayWiseEngine("Demo Test Engine")
        summary = load_demo_data(engine)
        
        if summary['playlists_created'] > 0:
            print(f"  ✅ Demo data loaded: {summary['playlists_created']} playlists, {summary['total_songs']} songs")
        else:
            issues.append("Demo data loading failed - no playlists created")
            print("  ❌ Demo data loading failed - no playlists created")
        
        # Test that songs were actually added
        total_songs = sum(len(playlist.get_songs()) for playlist in engine.playlists.values())
        if total_songs > 0:
            print(f"  ✅ Songs properly added to playlists: {total_songs} total")
        else:
            issues.append("Songs not properly added to playlists")
            print("  ❌ Songs not properly added to playlists")
    
    except Exception as e:
        issues.append(f"Demo data test failed: {e}")
        print(f"  ❌ Demo data test failed: {e}")
        traceback.print_exc()
    
    return issues

def test_streamlit_compatibility():
    """Test Streamlit app compatibility."""
    print("\n🌐 Testing Streamlit compatibility...")
    
    issues = []
    
    try:
        # Test if we can import the app module
        import app
        print("  ✅ App module imports OK")
        
        # Test session state simulation
        class MockSessionState:
            def __init__(self):
                from playwise_engine import PlayWiseEngine
                self.engine = PlayWiseEngine("Mock Streamlit Engine")
                self.current_page = "Dashboard"
                self.selected_playlist = None
        
        # Simulate creating engine like Streamlit would
        mock_session = MockSessionState()
        
        print("  ✅ Streamlit session state simulation OK")
        
        # Test that engine methods work
        stats = mock_session.engine.get_system_statistics()
        if 'playlists' in stats and 'engine_info' in stats:
            print("  ✅ Engine statistics method OK")
        else:
            issues.append("Engine statistics method failed")
            print("  ❌ Engine statistics method failed")
    
    except Exception as e:
        issues.append(f"Streamlit compatibility test failed: {e}")
        print(f"  ❌ Streamlit compatibility test failed: {e}")
        traceback.print_exc()
    
    return issues

def test_data_structures():
    """Test individual data structures."""
    print("\n🏗️ Testing data structures...")
    
    issues = []
    
    try:
        # Test playlist engine (doubly linked list)
        from playlist_engine import Playlist
        playlist = Playlist("Test")
        
        from song import Song
        song = Song("test-id", "Test Song", "Test Artist", 180)
        
        success = playlist.add_song(song)
        if success:
            print("  ✅ Playlist (Doubly Linked List) OK")
        else:
            issues.append("Playlist addition failed")
            print("  ❌ Playlist addition failed")
        
        # Test playback history (stack)
        from playback_history import PlaybackHistory
        history = PlaybackHistory()
        history.add_played_song(song)
        
        if len(history) > 0:
            print("  ✅ Playback History (Stack) OK")
        else:
            issues.append("Playback history failed")
            print("  ❌ Playback history failed")
        
        # Test rating tree (BST)
        from song_rating_tree import SongRatingTree
        rating_tree = SongRatingTree()
        success = rating_tree.insert_song(song, 5)
        
        if success:
            print("  ✅ Rating Tree (BST) OK")
        else:
            issues.append("Rating tree failed")
            print("  ❌ Rating tree failed")
        
        # Test song lookup (HashMap)
        from song_lookup import SongLookup
        lookup = SongLookup()
        lookup.add_song(song)
        
        found_song = lookup.get_song_by_id("test-id")
        if found_song:
            print("  ✅ Song Lookup (HashMap) OK")
        else:
            issues.append("Song lookup failed")
            print("  ❌ Song lookup failed")
        
        # Test artist blocklist (HashSet)
        from artist_blocklist import ArtistBlocklist
        blocklist = ArtistBlocklist()
        success = blocklist.add_artist("Test Artist")
        
        if success:
            print("  ✅ Artist Blocklist (HashSet) OK")
        else:
            issues.append("Artist blocklist failed")
            print("  ❌ Artist blocklist failed")
        
        # Test duration visualizer (Heaps)
        from duration_visualizer import PlayDurationVisualizer
        visualizer = PlayDurationVisualizer()
        visualizer.add_song(song)
        
        shortest = visualizer.get_shortest_song()
        if shortest:
            print("  ✅ Duration Visualizer (Heaps) OK")
        else:
            issues.append("Duration visualizer failed")
            print("  ❌ Duration visualizer failed")
    
    except Exception as e:
        issues.append(f"Data structures test failed: {e}")
        print(f"  ❌ Data structures test failed: {e}")
        traceback.print_exc()
    
    return issues

def check_file_dependencies():
    """Check if all required files exist."""
    print("\n📁 Checking file dependencies...")
    
    import os
    
    required_files = [
        'app.py',
        'playwise_engine.py',
        'song.py',
        'playlist_engine.py',
        'playback_history.py',
        'song_rating_tree.py',
        'song_lookup.py',
        'playlist_sorter.py',
        'system_snapshot.py',
        'artist_blocklist.py',
        'duration_visualizer.py',
        'demo_data.py',
        'config.py',
        'requirements.txt'
    ]
    
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            missing_files.append(file)
            print(f"  ❌ {file} (MISSING)")
    
    return missing_files

def main():
    """Run all diagnostic tests."""
    print("🎵 PlayWise System Diagnostics")
    print("=" * 50)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    all_issues = []
    
    # Check file dependencies
    missing_files = check_file_dependencies()
    if missing_files:
        all_issues.extend([f"Missing file: {f}" for f in missing_files])
    
    # Test imports
    import_issues = test_imports()
    all_issues.extend(import_issues)
    
    # Test engine functionality
    engine_issues = test_engine_functionality()
    all_issues.extend(engine_issues)
    
    # Test demo data
    demo_issues = test_demo_data()
    all_issues.extend(demo_issues)
    
    # Test data structures
    ds_issues = test_data_structures()
    all_issues.extend(ds_issues)
    
    # Test Streamlit compatibility
    streamlit_issues = test_streamlit_compatibility()
    all_issues.extend(streamlit_issues)
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 DIAGNOSTIC SUMMARY")
    print("=" * 50)
    
    if not all_issues:
        print("🎉 ALL TESTS PASSED!")
        print("✅ The PlayWise system is ready to run!")
        print("\nTo start the Streamlit app:")
        print("   streamlit run app.py")
        print("   OR")
        print("   python launch_app.py")
    else:
        print(f"❌ Found {len(all_issues)} issue(s):")
        for i, issue in enumerate(all_issues, 1):
            print(f"   {i}. {issue}")
        
        print("\n🔧 RECOMMENDATIONS:")
        if any("import" in issue.lower() for issue in all_issues):
            print("   - Install missing dependencies: pip install -r requirements.txt")
        if any("missing file" in issue.lower() for issue in all_issues):
            print("   - Ensure all PlayWise engine files are in the same directory")
        if any("failed" in issue.lower() for issue in all_issues):
            print("   - Check the detailed error messages above")
        
        print("   - After fixing issues, run this diagnostic again")
    
    print(f"\nCompleted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()
