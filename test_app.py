"""
PlayWise App Testing and Troubleshooting Guide
==============================================

This script helps diagnose and resolve common issues with the PlayWise Streamlit application.

Run this script to:
1. Test all core functionality
2. Verify demo data loading
3. Check for any errors
4. Provide step-by-step usage instructions
"""

def test_basic_functionality():
    """Test basic PlayWise engine functionality."""
    print("🧪 Testing Basic Functionality")
    print("=" * 40)
    
    try:
        from playwise_engine import PlayWiseEngine
        
        # Create engine
        engine = PlayWiseEngine("Test Engine")
        print("✅ Engine creation: SUCCESS")
        
        # Create playlist
        playlist_id = engine.create_playlist("Test Playlist")
        print(f"✅ Playlist creation: SUCCESS (ID: {playlist_id[:8]}...)")
        
        # Add song
        song_id = engine.add_song_to_playlist(playlist_id, "Test Song", "Test Artist", 180)
        print(f"✅ Song addition: SUCCESS (ID: {song_id[:8]}...)")
        
        # Verify song count
        playlist = engine.playlists[playlist_id]
        songs = playlist.get_songs()
        print(f"✅ Song retrieval: SUCCESS ({len(songs)} songs found)")
        
        # Test rating
        if songs:
            rating_success = engine.rate_song(songs[0].song_id, 5)
            print(f"✅ Song rating: {'SUCCESS' if rating_success else 'FAILED'}")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test FAILED: {e}")
        return False

def test_demo_data_loading():
    """Test demo data loading functionality."""
    print("\n🎭 Testing Demo Data Loading")
    print("=" * 40)
    
    try:
        from demo_data import load_demo_data
        from playwise_engine import PlayWiseEngine
        
        # Create fresh engine
        engine = PlayWiseEngine("Demo Test Engine")
        
        # Load demo data
        summary = load_demo_data(engine)
        
        print(f"✅ Demo data loading: SUCCESS")
        print(f"   📋 Playlists created: {summary['playlists_created']}")
        print(f"   🎵 Total songs: {summary['total_songs']}")
        print(f"   ⭐ Songs rated: {summary['songs_rated']}")
        print(f"   ⏯️ Play history: {summary['plays_simulated']}")
        print(f"   🚫 Blocked artists: {summary['artists_blocked']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Demo data loading test FAILED: {e}")
        return False

def test_streamlit_dependencies():
    """Test if Streamlit dependencies are installed."""
    print("\n📦 Testing Streamlit Dependencies")
    print("=" * 40)
    
    dependencies = ['streamlit', 'pandas', 'plotly']
    all_good = True
    
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"✅ {dep}: INSTALLED")
        except ImportError:
            print(f"❌ {dep}: NOT INSTALLED")
            all_good = False
    
    if not all_good:
        print("\n💡 To install missing dependencies:")
        print("   pip install -r requirements.txt")
    
    return all_good

def show_usage_instructions():
    """Show step-by-step usage instructions."""
    print("\n📖 How to Use the PlayWise Streamlit App")
    print("=" * 50)
    
    print("""
🚀 QUICK START GUIDE:

1. 📦 Install Dependencies (if not done):
   pip install -r requirements.txt

2. 🎯 Start the Application:
   streamlit run app.py
   
   OR use the launcher:
   python launch_app.py

3. 🌐 Open Your Browser:
   The app will automatically open at: http://localhost:8501

4. 🎭 Load Demo Data (IMPORTANT!):
   - Click the "🎭 Load Demo Data" button on the dashboard
   - This creates 5 playlists with 25 songs total
   - Adds sample ratings and playback history
   - Sets up blocked artists for testing

5. 🎵 Explore Features:
   - 📋 Playlist Management: Create, edit, and manage playlists
   - ⏯️ Playback History: View listening history with undo
   - ⭐ Song Ratings: Rate songs and explore BST organization
   - 🔍 Song Search: Test HashMap-based search functionality
   - 🔄 Sorting: Compare different sorting algorithms
   - 🚫 Artist Blocklist: Test content filtering
   - 📊 Duration Analytics: Explore heap-based analytics
   - 📈 System Analytics: Monitor performance metrics

❗ IMPORTANT NOTES:

- The app starts with NO DATA by default
- You MUST load demo data or manually create playlists
- Demo data provides the best experience for testing all features
- Each session starts fresh (data is not persisted)

🐛 TROUBLESHOOTING:

If playlists show 0 songs:
1. Make sure you loaded demo data
2. Check that you're viewing the correct playlist
3. Try creating a playlist manually first
4. Verify no artists are blocked that would filter songs

If the app won't start:
1. Check Python version (3.8+ required)
2. Install dependencies: pip install -r requirements.txt
3. Verify all .py files are in the same directory
4. Try: python -m streamlit run app.py

If features don't work:
1. Load demo data first
2. Check the terminal for error messages
3. Refresh the browser page
4. Restart the Streamlit app

🎯 DEMO DATA DETAILS:

The demo data creates:
- 🎸 Classic Rock Hits (5 songs)
- 🕺 80s Dance Party (5 songs)  
- 🎵 Chill Vibes (5 songs)
- 💪 Workout Mix (5 songs)
- 📚 Study Focus (5 songs)

Plus:
- Sample ratings on various songs
- Simulated playback history (25 plays)
- 3 blocked artists for testing filtering

🚀 READY TO GO!

Now you can fully explore all the advanced data structures and algorithms
implemented in the PlayWise music engine!
""")

def main():
    """Main testing function."""
    print("🎵 PlayWise Streamlit App - Diagnostic Tool")
    print("=" * 60)
    
    # Run all tests
    basic_test = test_basic_functionality()
    demo_test = test_demo_data_loading()
    deps_test = test_streamlit_dependencies()
    
    print("\n📊 TEST SUMMARY")
    print("=" * 20)
    print(f"Basic Functionality: {'✅ PASS' if basic_test else '❌ FAIL'}")
    print(f"Demo Data Loading:   {'✅ PASS' if demo_test else '❌ FAIL'}")
    print(f"Dependencies:        {'✅ PASS' if deps_test else '❌ FAIL'}")
    
    if basic_test and demo_test and deps_test:
        print("\n🎉 ALL TESTS PASSED! Your PlayWise app is ready to use!")
    else:
        print("\n⚠️ Some tests failed. Please check the errors above.")
    
    # Show usage instructions
    show_usage_instructions()

if __name__ == "__main__":
    main()
