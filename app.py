"""
PlayWise Streamlit Web Application
================================

A comprehensive web interface for the PlayWise music playlist management engine.
Built with Streamlit to provide an intuitive user experience for all features:

- Playlist Management (Doubly Linked Lists)
- Playback History (Stack)
- Song Rating System (BST)
- Song Search & Lookup (HashMap)
- Sorting Algorithms Comparison
- Artist Blocklist (HashSet)
- Duration Analytics (Min/Max Heaps)
- Real-time System Dashboard

Author: PlayWise Development Team
Date: August 2025
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import time
import json

# Import PlayWise modules
from playwise_engine import PlayWiseEngine
from playlist_sorter import SortCriteria, SortOrder
from song import Song
from demo_data import load_demo_data, load_minimal_demo, create_demo_engine
from config import APP_CONFIG, FEATURES, UI_CONFIG

# Configure Streamlit page
st.set_page_config(
    page_title="PlayWise Music Engine",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'engine' not in st.session_state:
    st.session_state.engine = PlayWiseEngine("PlayWise Web Engine")
    st.session_state.current_page = "Dashboard"
    st.session_state.selected_playlist = None

def main():
    """Main application entry point."""
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: #f8f9fa !important;
        padding: 1.5rem !important;
        border-radius: 10px !important;
        border-left: 4px solid #667eea !important;
        margin: 1rem 0 !important;
        border: 1px solid #e9ecef !important;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1) !important;
    }
    .feature-card h4 {
        color: #333 !important;
        margin-bottom: 0.5rem !important;
        font-size: 1.1rem !important;
    }
    .feature-card p {
        color: #666 !important;
        margin: 0.25rem 0 !important;
        font-size: 0.9rem !important;
    }
    .feature-card strong {
        color: #667eea !important;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        padding: 1.5rem !important;
        border-radius: 10px !important;
        text-align: center !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
        border: none !important;
        margin: 1rem 0 !important;
    }
    .metric-card h2 {
        color: white !important;
        margin: 0.5rem 0 !important;
        font-size: 2rem !important;
    }
    .metric-card h3 {
        color: white !important;
        margin: 0 !important;
        font-size: 1.5rem !important;
    }
    .metric-card p {
        color: white !important;
        margin: 0 !important;
        opacity: 0.9;
    }
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
    }
    .error-message {
        background: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
    }
    /* Override Streamlit's default metric styling */
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        border: none !important;
        padding: 1rem !important;
        border-radius: 10px !important;
        color: white !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
    }
    div[data-testid="metric-container"] > div {
        color: white !important;
    }
    div[data-testid="metric-container"] label {
        color: white !important;
        opacity: 0.9 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎵 PlayWise Music Playlist Management Engine</h1>
        <p>Advanced Data Structures & Algorithms in Action</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.title("🎛️ Navigation")
    
    pages = {
        "🏠 Dashboard": "dashboard",
        "📋 Playlist Management": "playlists",
        "⏯️ Playback History": "history",
        "⭐ Song Ratings": "ratings",
        "🔍 Song Search": "search",
        "🔄 Sorting Algorithms": "sorting",
        "🚫 Artist Blocklist": "blocklist",
        "📊 Duration Analytics": "duration",
        "📈 System Analytics": "analytics"
    }
    
    selected_page = st.sidebar.selectbox(
        "Choose a feature:",
        list(pages.keys()),
        index=0
    )
    
    st.session_state.current_page = pages[selected_page]
    
    # System status in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 System Status")
    
    engine = st.session_state.engine
    stats = engine.get_system_statistics()
    
    st.sidebar.metric("Total Playlists", stats['playlists']['count'])
    st.sidebar.metric("Total Songs", stats['playlists']['total_songs'])
    st.sidebar.metric("Total Operations", stats['engine_info']['total_operations'])
    st.sidebar.metric("Blocked Artists", len(engine.get_blocked_artists()))
    
    uptime = stats['engine_info']['uptime_seconds']
    st.sidebar.metric("Uptime", f"{int(uptime)}s")
    
    # Route to appropriate page
    if st.session_state.current_page == "dashboard":
        show_dashboard()
    elif st.session_state.current_page == "playlists":
        show_playlist_management()
    elif st.session_state.current_page == "history":
        show_playback_history()
    elif st.session_state.current_page == "ratings":
        show_rating_system()
    elif st.session_state.current_page == "search":
        show_song_search()
    elif st.session_state.current_page == "sorting":
        show_sorting_algorithms()
    elif st.session_state.current_page == "blocklist":
        show_artist_blocklist()
    elif st.session_state.current_page == "duration":
        show_duration_analytics()
    elif st.session_state.current_page == "analytics":
        show_system_analytics()

def show_dashboard():
    """Display the main dashboard with overview of all features."""
    
    st.header("🏠 PlayWise Dashboard")
    st.write("Welcome to the comprehensive music playlist management system!")
    
    engine = st.session_state.engine
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    stats = engine.get_system_statistics()
    
    with col1:
        st.metric(
            label="📋 Playlists", 
            value=stats['playlists']['count'],
            help="Total number of playlists in the system"
        )
    
    with col2:
        st.metric(
            label="🎵 Total Songs", 
            value=stats['playlists']['total_songs'],
            help="Total number of songs across all playlists"
        )
    
    with col3:
        st.metric(
            label="⚡ Operations", 
            value=stats['engine_info']['total_operations'],
            help="Total number of operations performed"
        )
    
    with col4:
        blocked_count = len(engine.get_blocked_artists())
        st.metric(
            label="🚫 Blocked Artists", 
            value=blocked_count,
            help="Number of artists in the blocklist"
        )
    
    st.markdown("---")
    
    # Feature overview
    st.subheader("🎯 Core Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>📋 Playlist Engine</h4>
            <p><strong>Data Structure:</strong> Doubly Linked Lists</p>
            <p><strong>Time Complexity:</strong> O(1) insertion/deletion</p>
            <p>Dynamic playlist management with efficient operations</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>⏯️ Playback History</h4>
            <p><strong>Data Structure:</strong> Stack (LIFO)</p>
            <p><strong>Time Complexity:</strong> O(1) operations</p>
            <p>Track listening history with undo functionality</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>⭐ Song Rating System</h4>
            <p><strong>Data Structure:</strong> Binary Search Tree</p>
            <p><strong>Time Complexity:</strong> O(log n) operations</p>
            <p>Organize songs by rating for quick retrieval</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>🔍 Song Search & Lookup</h4>
            <p><strong>Data Structure:</strong> HashMap</p>
            <p><strong>Time Complexity:</strong> O(1) average case</p>
            <p>Instant song retrieval and search capabilities</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>🔄 Sorting Algorithms</h4>
            <p><strong>Algorithms:</strong> Merge, Quick, Heap, Hybrid</p>
            <p><strong>Time Complexity:</strong> O(n log n)</p>
            <p>Multiple sorting options with performance comparison</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>🚫 Artist Blocklist</h4>
            <p><strong>Data Structure:</strong> HashSet</p>
            <p><strong>Time Complexity:</strong> O(1) filtering</p>
            <p>Automatic content filtering across all playlists</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>📊 Duration Analytics</h4>
            <p><strong>Data Structure:</strong> Min/Max Heaps</p>
            <p><strong>Time Complexity:</strong> O(log n) updates, O(1) extremes</p>
            <p>Real-time duration tracking and visualization</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>📈 System Analytics</h4>
            <p><strong>Features:</strong> Real-time Dashboard</p>
            <p><strong>Capabilities:</strong> Performance monitoring</p>
            <p>Comprehensive system insights and optimization</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick actions
    st.markdown("---")
    st.subheader("⚡ Quick Actions")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("🆕 Create Playlist", use_container_width=True):
            st.session_state.current_page = "playlists"
            st.rerun()
    
    with col2:
        if st.button("🎵 Add Songs", use_container_width=True):
            st.session_state.current_page = "playlists"
            st.rerun()
    
    with col3:
        if st.button("🔍 Search Songs", use_container_width=True):
            st.session_state.current_page = "search"
            st.rerun()
    
    with col4:
        if st.button("📊 View Analytics", use_container_width=True):
            st.session_state.current_page = "analytics"
            st.rerun()
    
    with col5:
        if st.button("🎭 Load Demo Data", use_container_width=True):
            with st.spinner("Loading demo data..."):
                # Clear existing data and reload
                st.session_state.engine = PlayWiseEngine("PlayWise Web Engine")
                engine = st.session_state.engine  # Update local reference
                summary = load_demo_data(engine)
                
                st.success(f"✅ Loaded {summary['playlists_created']} playlists with {summary['total_songs']} songs!")
                st.rerun()

def show_playlist_management():
    """Display playlist management interface."""
    
    st.header("📋 Playlist Management")
    st.write("Manage your playlists using doubly linked lists for optimal performance.")
    
    engine = st.session_state.engine
    
    # Create new playlist
    st.subheader("🆕 Create New Playlist")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        new_playlist_name = st.text_input("Playlist Name", placeholder="Enter playlist name...")
    
    with col2:
        if st.button("Create Playlist", type="primary"):
            if new_playlist_name:
                playlist_id = engine.create_playlist(new_playlist_name)
                st.success(f"✅ Created playlist: {new_playlist_name}")
                st.rerun()
            else:
                st.error("❌ Please enter a playlist name")
    
    st.markdown("---")
    
    # Display existing playlists
    playlists_info = engine.list_all_playlists()
    
    if playlists_info:
        st.subheader("📋 Your Playlists")
        
        # Playlist selector
        playlist_names = {info['name']: info['id'] for info in playlists_info}
        selected_playlist_name = st.selectbox(
            "Select a playlist to manage:",
            list(playlist_names.keys())
        )
        
        if selected_playlist_name:
            playlist_id = playlist_names[selected_playlist_name]
            st.session_state.selected_playlist = playlist_id
            
            # Display playlist info
            playlist_info = engine.get_playlist_info(playlist_id)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Songs", playlist_info['song_count'])
            with col2:
                st.metric("Duration", playlist_info['total_duration_formatted'])
            with col3:
                st.metric("Avg Rating", f"{playlist_info['average_rating']:.1f}⭐")
            with col4:
                st.metric("Unique Artists", playlist_info['unique_artists'])
            
            # Add song to playlist
            st.subheader("🎵 Add Song")
            
            col1, col2, col3, col4 = st.columns([3, 2, 2, 1])
            
            with col1:
                song_title = st.text_input("Song Title", key="add_title")
            with col2:
                song_artist = st.text_input("Artist", key="add_artist")
            with col3:
                song_duration = st.number_input("Duration (seconds)", min_value=1, value=180, key="add_duration")
            with col4:
                if st.button("Add Song", type="primary"):
                    if song_title and song_artist:
                        song_id = engine.add_song_to_playlist(playlist_id, song_title, song_artist, song_duration)
                        if song_id:
                            st.success(f"✅ Added: {song_title}")
                            st.rerun()
                        else:
                            st.error("❌ Failed to add song (artist may be blocked)")
                    else:
                        st.error("❌ Please fill in all fields")
            
            # Display songs in playlist
            playlist = engine.playlists[playlist_id]
            songs = playlist.get_songs()
            
            if songs:
                st.subheader("🎵 Songs in Playlist")
                
                # Create songs dataframe
                songs_data = []
                for i, song in enumerate(songs):
                    songs_data.append({
                        'Index': i,
                        'Title': song.title,
                        'Artist': song.artist,
                        'Duration': f"{song.duration//60}:{song.duration%60:02d}",
                        'Rating': '⭐' * song.rating if song.rating > 0 else 'Not rated',
                        'Plays': song.play_count
                    })
                
                df = pd.DataFrame(songs_data)
                st.dataframe(df, use_container_width=True)
                
                # Song operations
                st.subheader("🔧 Song Operations")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write("**Remove Song**")
                    remove_index = st.number_input("Song Index to Remove", min_value=0, max_value=len(songs)-1, value=0)
                    if st.button("Remove", type="secondary"):
                        if engine.remove_song_from_playlist(playlist_id, remove_index):
                            st.success(f"✅ Removed song at index {remove_index}")
                            st.rerun()
                        else:
                            st.error("❌ Failed to remove song")
                
                with col2:
                    st.write("**Move Song**")
                    from_index = st.number_input("From Index", min_value=0, max_value=len(songs)-1, value=0, key="move_from")
                    to_index = st.number_input("To Index", min_value=0, max_value=len(songs)-1, value=0, key="move_to")
                    if st.button("Move", type="secondary"):
                        if engine.move_song_in_playlist(playlist_id, from_index, to_index):
                            st.success(f"✅ Moved song from {from_index} to {to_index}")
                            st.rerun()
                        else:
                            st.error("❌ Failed to move song")
                
                with col3:
                    st.write("**Reverse Playlist**")
                    st.write(" ")  # Spacing
                    if st.button("Reverse Order", type="secondary"):
                        if engine.reverse_playlist(playlist_id):
                            st.success("✅ Playlist order reversed")
                            st.rerun()
                        else:
                            st.error("❌ Failed to reverse playlist")
                
                # Play songs
                st.subheader("▶️ Play Songs")
                play_index = st.number_input("Song Index to Play", min_value=0, max_value=len(songs)-1, value=0)
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("▶️ Play Song", type="primary"):
                        if engine.play_song(playlist_id, play_index):
                            st.success(f"✅ Now playing: {songs[play_index].title}")
                        else:
                            st.error("❌ Cannot play song (artist may be blocked)")
                
                with col2:
                    if st.button("⏪ Undo Last Play"):
                        undone_song = engine.undo_last_play()
                        if undone_song:
                            st.success(f"✅ Undid play of: {undone_song.title}")
                        else:
                            st.error("❌ No songs to undo")
            
            else:
                st.info("📭 This playlist is empty. Add some songs to get started!")
    
    else:
        st.info("📭 No playlists yet. Create your first playlist above!")

def show_playback_history():
    """Display playback history interface."""
    
    st.header("⏯️ Playback History")
    st.write("View your listening history managed by a stack data structure (LIFO).")
    
    engine = st.session_state.engine
    
    # Get recent plays
    recent_plays = engine.get_recent_plays(20)
    
    if recent_plays:
        st.subheader("📋 Recent Plays (Most Recent First)")
        
        # Create history dataframe
        history_data = []
        for i, song in enumerate(recent_plays):
            played_time = song.last_played.strftime('%H:%M:%S') if song.last_played else "Unknown"
            history_data.append({
                'Play #': len(recent_plays) - i,
                'Title': song.title,
                'Artist': song.artist,
                'Duration': f"{song.duration//60}:{song.duration%60:02d}",
                'Played At': played_time,
                'Total Plays': song.play_count
            })
        
        df = pd.DataFrame(history_data)
        st.dataframe(df, use_container_width=True)
        
        # History statistics
        st.subheader("📊 Listening Statistics")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Plays", len(recent_plays))
        
        with col2:
            total_duration = sum(song.duration for song in recent_plays)
            total_minutes = total_duration // 60
            st.metric("Total Listen Time", f"{total_minutes} minutes")
        
        with col3:
            unique_artists = len(set(song.artist for song in recent_plays))
            st.metric("Unique Artists", unique_artists)
        
        # Undo functionality
        st.subheader("⏪ Undo Operations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("⏪ Undo Last Play", type="secondary"):
                undone_song = engine.undo_last_play()
                if undone_song:
                    st.success(f"✅ Undid play of: {undone_song.title}")
                    st.rerun()
                else:
                    st.error("❌ No songs to undo")
        
        with col2:
            st.info("💡 Stack (LIFO) behavior: Last played song is removed first")
        
        # Visualization
        if len(recent_plays) > 1:
            st.subheader("📈 Play History Visualization")
            
            # Artist distribution
            artist_counts = {}
            for song in recent_plays:
                artist_counts[song.artist] = artist_counts.get(song.artist, 0) + 1
            
            if len(artist_counts) > 1:
                fig = px.pie(
                    values=list(artist_counts.values()),
                    names=list(artist_counts.keys()),
                    title="Most Played Artists"
                )
                st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("📭 No playback history yet. Start playing some songs!")
        
        # Show quick action to go to playlist management
        if st.button("🎵 Go to Playlists", type="primary"):
            st.session_state.current_page = "playlists"
            st.rerun()

def show_rating_system():
    """Display song rating system interface."""
    
    st.header("⭐ Song Rating System")
    st.write("Rate your songs and organize them using a Binary Search Tree for efficient retrieval.")
    
    engine = st.session_state.engine
    
    # Rate songs
    st.subheader("⭐ Rate a Song")
    
    # Get all songs
    all_songs = []
    for playlist in engine.playlists.values():
        all_songs.extend(playlist.get_songs())
    
    if all_songs:
        song_options = {f"{song.title} by {song.artist}": song.song_id for song in all_songs}
        
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1:
            selected_song_display = st.selectbox("Select a song to rate:", list(song_options.keys()))
        
        with col2:
            rating = st.selectbox("Rating", [1, 2, 3, 4, 5], index=4)
        
        with col3:
            if st.button("Rate Song", type="primary"):
                song_id = song_options[selected_song_display]
                if engine.rate_song(song_id, rating):
                    st.success(f"✅ Rated with {rating} stars!")
                    st.rerun()
                else:
                    st.error("❌ Failed to rate song")
        
        st.markdown("---")
        
        # Display songs by rating
        st.subheader("🏆 Songs by Rating")
        
        rating_tabs = st.tabs(["⭐⭐⭐⭐⭐ 5 Stars", "⭐⭐⭐⭐ 4 Stars", "⭐⭐⭐ 3 Stars", "⭐⭐ 2 Stars", "⭐ 1 Star"])
        
        for i, tab in enumerate(rating_tabs):
            with tab:
                rating_value = 5 - i
                songs_with_rating = engine.get_songs_by_rating(rating_value)
                
                if songs_with_rating:
                    songs_data = []
                    for song in songs_with_rating:
                        songs_data.append({
                            'Title': song.title,
                            'Artist': song.artist,
                            'Duration': f"{song.duration//60}:{song.duration%60:02d}",
                            'Play Count': song.play_count,
                            'Rating': '⭐' * rating_value
                        })
                    
                    df = pd.DataFrame(songs_data)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info(f"No songs rated with {rating_value} stars yet.")
        
        # Top rated songs
        st.subheader("🏆 Top Rated Songs")
        
        top_songs = engine.get_top_rated_songs(10)
        
        if top_songs:
            top_songs_data = []
            for i, song in enumerate(top_songs, 1):
                top_songs_data.append({
                    'Rank': i,
                    'Title': song.title,
                    'Artist': song.artist,
                    'Rating': '⭐' * song.rating,
                    'Play Count': song.play_count
                })
            
            df = pd.DataFrame(top_songs_data)
            st.dataframe(df, use_container_width=True)
        
        # Rating statistics
        st.subheader("📊 Rating Statistics")
        
        rating_stats = engine.rating_tree.get_rating_statistics()
        
        if rating_stats:
            col1, col2 = st.columns(2)
            
            with col1:
                # Rating distribution chart
                ratings = list(rating_stats.keys())
                counts = list(rating_stats.values())
                
                fig = px.bar(
                    x=[f"{r} Stars" for r in ratings],
                    y=counts,
                    title="Rating Distribution",
                    labels={'x': 'Rating', 'y': 'Number of Songs'}
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Rating metrics
                total_rated = sum(rating_stats.values())
                if total_rated > 0:
                    avg_rating = sum(r * c for r, c in rating_stats.items()) / total_rated
                    st.metric("Total Rated Songs", total_rated)
                    st.metric("Average Rating", f"{avg_rating:.1f}⭐")
                    
                    highest_rated = max(rating_stats.keys())
                    st.metric("Highest Rating Given", f"{highest_rated}⭐")
        
    else:
        st.info("📭 No songs available to rate. Add some songs to your playlists first!")
        
        if st.button("🎵 Go to Playlists", type="primary"):
            st.session_state.current_page = "playlists"
            st.rerun()

def show_song_search():
    """Display song search interface."""
    
    st.header("🔍 Song Search & Lookup")
    st.write("Search for songs using HashMap for O(1) average case lookup performance.")
    
    engine = st.session_state.engine
    
    # Search options
    search_type = st.selectbox(
        "Search Type",
        ["🎯 Exact Title Search", "🔍 Partial Title Search", "🎤 Artist Search", "🆔 Song ID Search"]
    )
    
    search_query = st.text_input("Enter search query:", placeholder="Type your search...")
    
    if st.button("🔍 Search", type="primary") and search_query:
        results = []  # Initialize results
        with st.spinner("Searching..."):
            # Debug information
            all_songs_count = sum(len(playlist.get_songs()) for playlist in engine.playlists.values())
            lookup_stats = engine.song_lookup.get_statistics()
            
            st.write(f"🔍 Debug Info: {all_songs_count} songs in playlists, {lookup_stats['total_songs']} in search index")
            
            if search_type == "🎯 Exact Title Search":
                results = engine.search_songs_by_title(search_query)
                st.write(f"🎯 Searching for exact title: '{search_query}'")
            elif search_type == "🔍 Partial Title Search":
                results = engine.search_songs_by_partial_title(search_query)
                st.write(f"🔍 Searching for partial title: '{search_query}'")
            elif search_type == "🎤 Artist Search":
                results = engine.search_songs_by_artist(search_query)
                st.write(f"🎤 Searching for artist: '{search_query}'")
            elif search_type == "🆔 Song ID Search":
                song = engine.search_song_by_id(search_query)
                results = [song] if song else []
                st.write(f"🆔 Searching for song ID: '{search_query}'")
            
            # Show indexed titles for debugging
            if st.checkbox("Show all indexed titles (Debug)"):
                st.write("📋 All indexed titles:")
                for title_key in list(engine.song_lookup.title_to_songs.keys())[:10]:  # Show first 10
                    st.write(f"  - '{title_key}'")
                if len(engine.song_lookup.title_to_songs) > 10:
                    st.write(f"  ... and {len(engine.song_lookup.title_to_songs) - 10} more")
        
        # Display results
        if results:
            st.success(f"✅ Found {len(results)} song(s)")
            
            results_data = []
            for song in results:
                results_data.append({
                    'Title': song.title,
                    'Artist': song.artist,
                    'Duration': f"{song.duration//60}:{song.duration%60:02d}",
                    'Rating': '⭐' * song.rating if song.rating > 0 else 'Not rated',
                    'Play Count': song.play_count,
                    'Song ID': song.song_id[:8] + "..."  # Shortened for display
                })
            
            df = pd.DataFrame(results_data)
            st.dataframe(df, use_container_width=True)
            
        else:
            st.warning(f"❌ No songs found for '{search_query}'")
    
    # Search statistics
    st.subheader("📊 Search System Statistics")
    
    lookup_stats = engine.song_lookup.get_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Indexed Songs", lookup_stats['total_songs'])
    
    with col2:
        st.metric("Unique Titles", lookup_stats['unique_titles'])
    
    with col3:
        st.metric("Cache Hit Rate", f"{lookup_stats['cache_hit_rate']:.1%}")
    
    with col4:
        st.metric("Search Performance", "O(1) avg case")
    
    # Quick search examples
    st.subheader("💡 Quick Search Examples")
    
    # Get some example songs
    all_songs = []
    for playlist in engine.playlists.values():
        all_songs.extend(playlist.get_songs())
    
    if all_songs:
        st.write("Try searching for:")
        
        example_songs = all_songs[:3]  # Get first 3 songs as examples
        
        col1, col2, col3 = st.columns(3)
        
        for i, (col, song) in enumerate(zip([col1, col2, col3], example_songs)):
            with col:
                if st.button(f"🎵 '{song.title}'", key=f"example_{i}"):
                    # Auto-fill search
                    st.session_state.search_query = song.title
                    st.rerun()
    
    # Performance testing
    st.subheader("⚡ Performance Testing")
    
    if st.button("🧪 Test Search Performance"):
        if all_songs:
            # Test search performance
            import time
            
            test_song = all_songs[0]
            iterations = 1000
            
            start_time = time.time()
            for _ in range(iterations):
                engine.search_song_by_id(test_song.song_id)
            end_time = time.time()
            
            avg_time = ((end_time - start_time) / iterations) * 1000  # Convert to milliseconds
            
            st.success(f"✅ Performed {iterations} lookups in {avg_time:.3f}ms average per lookup")
            st.info("💡 This demonstrates the O(1) average case performance of HashMap lookups")
        else:
            st.warning("❌ No songs available for performance testing")

def show_sorting_algorithms():
    """Display sorting algorithms interface."""
    
    st.header("🔄 Sorting Algorithms")
    st.write("Sort your playlists using various algorithms and compare their performance.")
    
    engine = st.session_state.engine
    
    # Select playlist to sort
    playlists_info = engine.list_all_playlists()
    
    if playlists_info:
        playlist_names = {info['name']: info['id'] for info in playlists_info}
        selected_playlist_name = st.selectbox("Select playlist to sort:", list(playlist_names.keys()))
        
        if selected_playlist_name:
            playlist_id = playlist_names[selected_playlist_name]
            playlist = engine.playlists[playlist_id]
            songs = playlist.get_songs()
            
            if songs:
                st.subheader("🔧 Sort Configuration")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    sort_criteria = st.selectbox("Sort By:", [
                        "title", "artist", "duration", "rating"
                    ])
                
                with col2:
                    sort_order = st.selectbox("Order:", ["ascending", "descending"])
                
                with col3:
                    algorithm = st.selectbox("Algorithm:", [
                        "merge", "quick", "heap", "hybrid"
                    ])
                
                # Current playlist state
                st.subheader("📋 Current Playlist")
                
                current_data = []
                for i, song in enumerate(songs):
                    current_data.append({
                        'Index': i,
                        'Title': song.title,
                        'Artist': song.artist,
                        'Duration': f"{song.duration//60}:{song.duration%60:02d}",
                        'Rating': song.rating,
                        'Play Count': song.play_count
                    })
                
                df = pd.DataFrame(current_data)
                st.dataframe(df, use_container_width=True)
                
                # Sort button
                if st.button("🔄 Sort Playlist", type="primary"):
                    # Map string values to enum values
                    criteria_map = {
                        "title": SortCriteria.TITLE,
                        "artist": SortCriteria.ARTIST, 
                        "duration": SortCriteria.DURATION,
                        "rating": SortCriteria.RATING
                    }
                    
                    order_map = {
                        "ascending": SortOrder.ASCENDING,
                        "descending": SortOrder.DESCENDING
                    }
                    
                    criteria_enum = criteria_map[sort_criteria]
                    order_enum = order_map[sort_order]
                    
                    if engine.sort_playlist(playlist_id, criteria_enum, order_enum, algorithm):
                        st.success(f"✅ Sorted by {sort_criteria} ({sort_order}) using {algorithm} sort")
                        st.rerun()
                    else:
                        st.error("❌ Failed to sort playlist")
                
                # Algorithm comparison
                st.subheader("📊 Algorithm Performance Comparison")
                
                if st.button("🧪 Compare All Algorithms"):
                    criteria_enum = {
                        "title": SortCriteria.TITLE,
                        "artist": SortCriteria.ARTIST,
                        "duration": SortCriteria.DURATION,
                        "rating": SortCriteria.RATING
                    }[sort_criteria]
                    
                    with st.spinner("Running algorithm comparison..."):
                        comparison_results = engine.compare_sort_algorithms(playlist_id, criteria_enum)
                    
                    if comparison_results:
                        # Create comparison dataframe
                        comparison_data = []
                        for algo, metrics in comparison_results.items():
                            comparison_data.append({
                                'Algorithm': algo.title(),
                                'Duration (ms)': f"{metrics['duration_ms']:.2f}",
                                'Comparisons': metrics['comparisons'],
                                'Swaps': metrics['swaps'],
                                'Memory Efficient': '✅' if metrics['memory_efficient'] else '❌',
                                'Stable': '✅' if metrics['stable'] else '❌'
                            })
                        
                        comp_df = pd.DataFrame(comparison_data)
                        st.dataframe(comp_df, use_container_width=True)
                        
                        # Performance visualization
                        fig = px.bar(
                            comp_df,
                            x='Algorithm',
                            y='Duration (ms)',
                            title='Algorithm Performance Comparison',
                            labels={'Duration (ms)': 'Execution Time (ms)'}
                        )
                        st.plotly_chart(fig, use_container_width=True)
                
                # Algorithm explanations
                st.subheader("📚 Algorithm Complexity Analysis")
                
                algo_info = {
                    "Merge Sort": {
                        "Time": "O(n log n) guaranteed",
                        "Space": "O(n)",
                        "Stable": "Yes",
                        "Description": "Divide-and-conquer algorithm with consistent performance"
                    },
                    "Quick Sort": {
                        "Time": "O(n log n) average, O(n²) worst",
                        "Space": "O(log n) average",
                        "Stable": "No",
                        "Description": "In-place sorting with good average performance"
                    },
                    "Heap Sort": {
                        "Time": "O(n log n) guaranteed",
                        "Space": "O(1)",
                        "Stable": "No",
                        "Description": "In-place sorting with guaranteed performance"
                    },
                    "Hybrid Sort": {
                        "Time": "O(n log n) adaptive",
                        "Space": "Varies",
                        "Stable": "Depends on selection",
                        "Description": "Intelligently selects best algorithm based on data characteristics"
                    }
                }
                
                for algo, info in algo_info.items():
                    with st.expander(f"📖 {algo}"):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.write(f"**Time Complexity:** {info['Time']}")
                            st.write(f"**Space Complexity:** {info['Space']}")
                        with col2:
                            st.write(f"**Stable:** {info['Stable']}")
                            st.write(f"**Description:** {info['Description']}")
            
            else:
                st.info("📭 This playlist is empty. Add some songs first!")
    
    else:
        st.info("📭 No playlists available. Create a playlist first!")
        
        if st.button("🎵 Go to Playlists", type="primary"):
            st.session_state.current_page = "playlists"
            st.rerun()

def show_artist_blocklist():
    """Display artist blocklist interface."""
    
    st.header("🚫 Artist Blocklist")
    st.write("Block artists to automatically filter their content using HashSet for O(1) operations.")
    
    engine = st.session_state.engine
    
    # Add artist to blocklist
    st.subheader("🚫 Block Artist")
    
    col1, col2, col3 = st.columns([3, 2, 1])
    
    with col1:
        artist_to_block = st.text_input("Artist Name", placeholder="Enter artist name to block...")
    
    with col2:
        block_reason = st.text_input("Reason (optional)", placeholder="Why block this artist?")
    
    with col3:
        if st.button("Block Artist", type="primary"):
            if artist_to_block:
                success = engine.block_artist(artist_to_block, block_reason or None)
                if success:
                    st.success(f"✅ Blocked: {artist_to_block}")
                    st.rerun()
                else:
                    st.warning(f"⚠️ {artist_to_block} is already blocked")
            else:
                st.error("❌ Please enter an artist name")
    
    # Batch block artists
    st.subheader("📦 Batch Block Artists")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        batch_artists = st.text_area(
            "Artist Names (one per line)",
            placeholder="Artist 1\nArtist 2\nArtist 3...",
            height=100
        )
    
    with col2:
        batch_reason = st.text_input("Batch Reason", placeholder="Reason for all")
        if st.button("Block All", type="secondary"):
            if batch_artists:
                artist_list = [artist.strip() for artist in batch_artists.split('\n') if artist.strip()]
                if artist_list:
                    results = engine.block_multiple_artists(artist_list, batch_reason or None)
                    successful = sum(1 for success in results.values() if success)
                    st.success(f"✅ Blocked {successful}/{len(artist_list)} artists")
                    st.rerun()
            else:
                st.error("❌ Please enter artist names")
    
    st.markdown("---")
    
    # Display blocked artists
    blocked_artists = engine.get_blocked_artists()
    
    if blocked_artists:
        st.subheader("🚫 Currently Blocked Artists")
        
        # Create blocked artists dataframe
        blocked_data = []
        for artist_info in blocked_artists:
            blocked_time = artist_info['blocked_at'].strftime('%Y-%m-%d %H:%M:%S') if artist_info['blocked_at'] else 'Unknown'
            blocked_data.append({
                'Artist': artist_info['name'],
                'Reason': artist_info['reason'],
                'Blocked At': blocked_time
            })
        
        df = pd.DataFrame(blocked_data)
        st.dataframe(df, use_container_width=True)
        
        # Unblock functionality
        st.subheader("✅ Unblock Artist")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            artist_names = [info['name'] for info in blocked_artists]
            artist_to_unblock = st.selectbox("Select artist to unblock:", artist_names)
        
        with col2:
            if st.button("Unblock", type="secondary"):
                if engine.unblock_artist(artist_to_unblock):
                    st.success(f"✅ Unblocked: {artist_to_unblock}")
                    st.rerun()
                else:
                    st.error("❌ Failed to unblock artist")
        
        # Clear all blocked artists
        if st.button("🗑️ Clear All Blocked Artists", type="secondary"):
            count = engine.artist_blocklist.clear_blocklist()
            st.success(f"✅ Unblocked {count} artists")
            st.rerun()
    
    else:
        st.info("✅ No artists are currently blocked")
    
    # Blocklist statistics
    st.subheader("📊 Blocklist Statistics")
    
    stats = engine.get_blocklist_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Blocked Artists", stats['total_blocked_artists'])
    
    with col2:
        st.metric("Total Blocks", stats['total_blocks_performed'])
    
    with col3:
        st.metric("Songs Filtered", stats['songs_filtered_count'])
    
    with col4:
        st.metric("Memory Usage", f"{stats['memory_usage_bytes']} bytes")
    
    # Test filtering
    st.subheader("🧪 Test Artist Filtering")
    
    col1, col2 = st.columns(2)
    
    with col1:
        test_artist = st.text_input("Test Artist Name", placeholder="Enter artist name to test...")
    
    with col2:
        if st.button("Test Filter", type="secondary"):
            if test_artist:
                is_blocked = engine.is_artist_blocked(test_artist)
                if is_blocked:
                    st.error(f"🚫 '{test_artist}' is BLOCKED")
                else:
                    st.success(f"✅ '{test_artist}' is NOT blocked")
            else:
                st.error("❌ Please enter an artist name")
    
    # Show example of filtering in action
    if blocked_artists:
        st.subheader("💡 Filtering in Action")
        st.info("🔍 When you try to add songs or play music, blocked artists are automatically filtered out using O(1) HashSet lookups!")
        
        example_blocked = blocked_artists[0]['name']
        st.write(f"**Example:** Try adding a song by '{example_blocked}' in the Playlist Management section - it will be automatically blocked!")

def show_duration_analytics():
    """Display duration analytics interface."""
    
    st.header("📊 Duration Analytics")
    st.write("Analyze song durations using Min/Max Heaps for efficient extreme value tracking.")
    
    engine = st.session_state.engine
    
    # Global duration summary
    global_summary = engine.get_global_duration_summary()
    
    if global_summary['song_count'] > 0:
        st.subheader("🌍 Global Duration Statistics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Duration", global_summary['total_duration_formatted'])
        
        with col2:
            st.metric("Total Songs", global_summary['song_count'])
        
        with col3:
            st.metric("Average Duration", f"{global_summary['average_duration']:.1f}s")
        
        with col4:
            st.metric("Median Duration", f"{global_summary['median_duration']:.1f}s")
        
        # Extreme values (from heaps)
        st.subheader("⚡ Extreme Values (O(1) Heap Access)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🏃 Shortest Song:**")
            if global_summary['shortest_song']:
                shortest = global_summary['shortest_song']
                st.info(f"🎵 {shortest['title']} by {shortest['artist']} ({shortest['duration']}s)")
            else:
                st.warning("No shortest song found")
        
        with col2:
            st.write("**🐌 Longest Song:**")
            if global_summary['longest_song']:
                longest = global_summary['longest_song']
                st.info(f"🎵 {longest['title']} by {longest['artist']} ({longest['duration']}s)")
            else:
                st.warning("No longest song found")
        
        # Top extremes
        st.subheader("🏆 Top 5 Extremes")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**⚡ Shortest Songs:**")
            for i, song in enumerate(global_summary['top_shortest_songs'], 1):
                duration_formatted = f"{song['duration']//60}:{song['duration']%60:02d}"
                st.write(f"{i}. {song['title']} - {duration_formatted}")
        
        with col2:
            st.write("**🎭 Longest Songs:**")
            for i, song in enumerate(global_summary['top_longest_songs'], 1):
                duration_formatted = f"{song['duration']//60}:{song['duration']%60:02d}"
                st.write(f"{i}. {song['title']} - {duration_formatted}")
        
        # Duration distribution
        st.subheader("📊 Duration Distribution")
        
        distribution = global_summary['duration_distribution']
        
        if distribution:
            # Create distribution chart
            ranges = list(distribution.keys())
            counts = list(distribution.values())
            
            fig = px.bar(
                x=ranges,
                y=counts,
                title="Song Duration Distribution",
                labels={'x': 'Duration Range', 'y': 'Number of Songs'}
            )
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, use_container_width=True)
        
        # Playlist comparison
        st.subheader("🔍 Playlist Duration Comparison")
        
        playlist_comparisons = engine.get_playlist_duration_comparison()
        
        if playlist_comparisons:
            comparison_data = []
            for playlist_data in playlist_comparisons:
                comparison_data.append({
                    'Playlist': playlist_data['playlist_name'],
                    'Total Duration': playlist_data['total_duration_formatted'],
                    'Song Count': playlist_data['song_count'],
                    'Average Duration': f"{playlist_data['average_duration']:.1f}s",
                    'Shortest Song': playlist_data['shortest_song']['title'] if playlist_data['shortest_song'] else 'N/A',
                    'Longest Song': playlist_data['longest_song']['title'] if playlist_data['longest_song'] else 'N/A'
                })
            
            df = pd.DataFrame(comparison_data)
            st.dataframe(df, use_container_width=True)
            
            # Playlist duration chart
            durations = [p['total_duration'] for p in playlist_comparisons]
            names = [p['playlist_name'] for p in playlist_comparisons]
            
            fig = px.pie(
                values=durations,
                names=names,
                title="Playlist Duration Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Duration range search
        st.subheader("🔍 Find Songs by Duration Range")
        
        col1, col2, col3 = st.columns([2, 2, 1])
        
        with col1:
            min_duration = st.number_input("Minimum Duration (seconds)", min_value=0, value=60)
        
        with col2:
            max_duration = st.number_input("Maximum Duration (seconds)", min_value=0, value=300)
        
        with col3:
            if st.button("🔍 Search", type="primary"):
                matching_songs = engine.find_songs_by_duration_range(min_duration, max_duration)
                
                if matching_songs:
                    st.success(f"✅ Found {len(matching_songs)} songs")
                    
                    search_data = []
                    for song_info in matching_songs:
                        song = song_info['song']
                        search_data.append({
                            'Title': song['title'],
                            'Artist': song['artist'],
                            'Duration': f"{song['duration']//60}:{song['duration']%60:02d}",
                            'Playlist': song_info['playlist']
                        })
                    
                    df = pd.DataFrame(search_data)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.warning(f"❌ No songs found in range {min_duration}-{max_duration} seconds")
        
        # Performance metrics
        st.subheader("⚡ Performance Metrics")
        
        perf_metrics = global_summary['performance_metrics']
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Operations", perf_metrics['total_operations'])
        
        with col2:
            st.metric("Heap Efficiency", f"{perf_metrics['heap_efficiency']:.1%}")
        
        with col3:
            st.metric("Memory Efficiency", f"{perf_metrics['memory_efficiency']:.1%}")
        
        with col4:
            st.metric("Pending Cleanup", perf_metrics['removed_songs_pending'])
        
        # Optimization
        if st.button("🔧 Optimize Duration Tracking", type="secondary"):
            optimization_results = engine.optimize_duration_tracking()
            
            if optimization_results['optimization_performed']:
                st.success("✅ Optimization completed!")
                st.info(f"🧹 Cleaned {optimization_results['removed_entries_cleaned']} entries")
                st.info(f"📈 Heap efficiency: {optimization_results['heap_efficiency_before']:.1%} → {optimization_results['heap_efficiency_after']:.1%}")
                st.rerun()
    
    else:
        st.info("📭 No songs available for duration analysis. Add some songs first!")
        
        if st.button("🎵 Go to Playlists", type="primary"):
            st.session_state.current_page = "playlists"
            st.rerun()

def show_system_analytics():
    """Display comprehensive system analytics."""
    
    st.header("📈 System Analytics")
    st.write("Comprehensive insights into your PlayWise engine performance and usage.")
    
    engine = st.session_state.engine
    
    # System overview
    st.subheader("🖥️ System Overview")
    
    stats = engine.get_system_statistics()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        uptime = stats['engine_info']['uptime_seconds']
        uptime_formatted = f"{int(uptime//60)}m {int(uptime%60)}s"
        st.metric("Uptime", uptime_formatted)
    
    with col2:
        st.metric("Total Operations", stats['engine_info']['total_operations'])
    
    with col3:
        st.metric("Cache Hit Rate", f"{stats['lookup_system']['cache_hit_rate']:.1%}")
    
    with col4:
        st.metric("History Size", f"{stats['playback_history']['size']}/{stats['playback_history']['max_size']}")
    
    # Specialized analytics
    st.subheader("🎯 Specialized Features Analytics")
    
    specialized_analytics = engine.export_specialized_analytics()
    
    # Blocklist analytics
    st.write("**🚫 Artist Blocklist:**")
    blocklist_stats = specialized_analytics['blocklist_analytics']['statistics']
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Blocked Artists", blocklist_stats['total_blocked_artists'])
    with col2:
        st.metric("Songs Filtered", blocklist_stats['songs_filtered_count'])
    with col3:
        st.metric("Effectiveness", f"{blocklist_stats['blocklist_effectiveness']:.1f}%")
    
    # Duration analytics
    st.write("**📊 Duration Analytics:**")
    duration_stats = specialized_analytics['duration_analytics']['global_summary']
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Duration", duration_stats['total_duration_formatted'])
    with col2:
        st.metric("Tracked Songs", duration_stats['song_count'])
    with col3:
        st.metric("Avg Duration", f"{duration_stats['average_duration']:.1f}s")
    
    # Performance visualization
    st.subheader("📊 Performance Visualization")
    
    # Operations over time (simulated)
    operations_data = []
    current_ops = stats['engine_info']['total_operations']
    for i in range(10):
        operations_data.append({
            'Time': f"T-{9-i}",
            'Operations': max(0, current_ops - (9-i) * 5)
        })
    
    fig = px.line(
        operations_data,
        x='Time',
        y='Operations',
        title='Operations Over Time',
        markers=True
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Data structure usage
    st.subheader("🏗️ Data Structure Usage")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Memory usage breakdown
        memory_data = {
            'Component': ['Playlists', 'Lookup System', 'Rating Tree', 'Playback History', 'Blocklist', 'Duration Tracker'],
            'Usage': [30, 25, 15, 10, 10, 10]  # Simulated percentages
        }
        
        fig = px.pie(
            values=memory_data['Usage'],
            names=memory_data['Component'],
            title='Memory Usage by Component'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Performance comparison
        perf_data = {
            'Operation': ['Playlist Add', 'Song Search', 'Artist Block', 'Duration Query', 'Rating Insert'],
            'Complexity': ['O(1)', 'O(1)', 'O(1)', 'O(1)', 'O(log n)'],
            'Performance': [95, 99, 99, 98, 90]  # Simulated performance scores
        }
        
        fig = px.bar(
            perf_data,
            x='Operation',
            y='Performance',
            title='Operation Performance Scores',
            labels={'Performance': 'Efficiency %'}
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
    
    # System optimization
    st.subheader("🔧 System Optimization")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🧹 Optimize System", type="primary"):
            optimization_results = engine.optimize_system()
            
            if optimization_results['performance_improved']:
                st.success("✅ System optimization completed!")
                st.json(optimization_results)
                st.rerun()
    
    with col2:
        if st.button("📤 Export Analytics", type="secondary"):
            analytics_export = engine.export_specialized_analytics()
            
            # Convert to JSON string for download
            json_str = json.dumps(analytics_export, indent=2, default=str)
            
            st.download_button(
                label="💾 Download Analytics JSON",
                data=json_str,
                file_name=f"playwise_analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )
    
    # Raw system data
    with st.expander("🔍 Raw System Data"):
        st.json(stats)
    
    with st.expander("📊 Specialized Features Data"):
        st.json(specialized_analytics)

if __name__ == "__main__":
    main()
