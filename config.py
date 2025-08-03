"""
PlayWise Streamlit Application Configuration
==========================================

Configuration settings for the PlayWise web application.
Modify these settings to customize the application behavior.
"""

# =================================================================
# APPLICATION SETTINGS
# =================================================================

APP_CONFIG = {
    # Basic application settings
    "app_title": "PlayWise Music Engine",
    "app_icon": "🎵",
    "layout": "wide",  # "centered" or "wide"
    "initial_sidebar_state": "expanded",  # "expanded", "collapsed", "auto"
    
    # Theme and styling
    "primary_color": "#667eea",
    "secondary_color": "#764ba2",
    "background_color": "#f8f9fa",
    "text_color": "#333333",
    
    # Performance settings
    "max_history_size": 100,
    "default_songs_per_page": 20,
    "cache_ttl": 300,  # seconds
    
    # Default values
    "default_song_duration": 180,  # seconds
    "default_rating": 3,
    "default_playlist_name": "My Playlist"
}

# =================================================================
# FEATURE FLAGS
# =================================================================

FEATURES = {
    # Enable/disable specific features
    "playlist_management": True,
    "playback_history": True,
    "song_ratings": True,
    "song_search": True,
    "sorting_algorithms": True,
    "artist_blocklist": True,
    "duration_analytics": True,
    "system_analytics": True,
    
    # Advanced features
    "performance_testing": True,
    "algorithm_comparison": True,
    "data_export": True,
    "optimization_tools": True,
    
    # Debug features
    "show_raw_data": True,
    "show_performance_metrics": True,
    "show_debug_info": False
}

# =================================================================
# UI CUSTOMIZATION
# =================================================================

UI_CONFIG = {
    # Page titles and descriptions
    "page_titles": {
        "dashboard": "🏠 PlayWise Dashboard",
        "playlists": "📋 Playlist Management", 
        "history": "⏯️ Playback History",
        "ratings": "⭐ Song Ratings",
        "search": "🔍 Song Search",
        "sorting": "🔄 Sorting Algorithms",
        "blocklist": "🚫 Artist Blocklist",
        "duration": "📊 Duration Analytics",
        "analytics": "📈 System Analytics"
    },
    
    # Navigation menu
    "sidebar_title": "🎛️ Navigation",
    "status_section_title": "📊 System Status",
    
    # Colors for different message types
    "colors": {
        "success": "#d4edda",
        "error": "#f8d7da", 
        "warning": "#fff3cd",
        "info": "#d1ecf1"
    },
    
    # Chart configurations
    "chart_height": 400,
    "chart_template": "plotly_white",
    "show_chart_toolbar": True
}

# =================================================================
# SAMPLE DATA
# =================================================================

SAMPLE_DATA = {
    # Sample songs for demo purposes
    "sample_songs": [
        {"title": "Bohemian Rhapsody", "artist": "Queen", "duration": 355},
        {"title": "Stairway to Heaven", "artist": "Led Zeppelin", "duration": 482},
        {"title": "Hotel California", "artist": "Eagles", "duration": 391},
        {"title": "Sweet Child O' Mine", "artist": "Guns N' Roses", "duration": 356},
        {"title": "November Rain", "artist": "Guns N' Roses", "duration": 537},
        {"title": "Imagine", "artist": "John Lennon", "duration": 183},
        {"title": "Billie Jean", "artist": "Michael Jackson", "duration": 294},
        {"title": "Like a Rolling Stone", "artist": "Bob Dylan", "duration": 370},
        {"title": "Purple Haze", "artist": "Jimi Hendrix", "duration": 169},
        {"title": "Good Vibrations", "artist": "The Beach Boys", "duration": 218}
    ],
    
    # Sample playlists
    "sample_playlists": [
        "Classic Rock Hits",
        "80s Favorites", 
        "Chill Vibes",
        "Workout Mix",
        "Study Music"
    ],
    
    # Sample artists to demonstrate blocking
    "sample_blocked_artists": [
        "Artist to Block 1",
        "Artist to Block 2"
    ]
}

# =================================================================
# PERFORMANCE SETTINGS
# =================================================================

PERFORMANCE = {
    # Algorithm comparison settings
    "comparison_iterations": 5,
    "max_comparison_songs": 1000,
    
    # Visualization settings
    "max_chart_points": 100,
    "animation_duration": 500,
    
    # Memory management
    "auto_cleanup_threshold": 1000,
    "cache_cleanup_interval": 3600,  # seconds
    
    # Operation limits
    "max_batch_operations": 100,
    "operation_timeout": 30  # seconds
}

# =================================================================
# HELPER FUNCTIONS
# =================================================================

def get_app_config():
    """Get the complete application configuration."""
    return {
        "app": APP_CONFIG,
        "features": FEATURES,
        "ui": UI_CONFIG,
        "sample_data": SAMPLE_DATA,
        "performance": PERFORMANCE
    }

def is_feature_enabled(feature_name):
    """Check if a specific feature is enabled."""
    return FEATURES.get(feature_name, False)

def get_sample_songs():
    """Get sample songs for demo purposes."""
    return SAMPLE_DATA["sample_songs"]

def get_ui_color(color_type):
    """Get UI color for specific message types."""
    return UI_CONFIG["colors"].get(color_type, "#000000")

# =================================================================
# VALIDATION
# =================================================================

def validate_config():
    """Validate the configuration settings."""
    errors = []
    
    # Check required settings
    if not APP_CONFIG.get("app_title"):
        errors.append("app_title is required")
    
    if APP_CONFIG.get("max_history_size", 0) <= 0:
        errors.append("max_history_size must be positive")
    
    # Check feature dependencies
    if FEATURES.get("algorithm_comparison") and not FEATURES.get("sorting_algorithms"):
        errors.append("algorithm_comparison requires sorting_algorithms to be enabled")
    
    return errors

# Run validation on import
_validation_errors = validate_config()
if _validation_errors:
    print("⚠️ Configuration validation errors:")
    for error in _validation_errors:
        print(f"   - {error}")
