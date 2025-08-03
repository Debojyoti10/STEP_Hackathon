# 🎵 PlayWise Music Playlist Management Engine

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code Style: Type Annotated](https://img.shields.io/badge/code%20style-type%20annotated-green.svg)](https://docs.python.org/3/library/typing.html)

A comprehensive music playlist management engine built with advanced data structures and algorithms. This project demonstrates the implementation of multiple computer science concepts in a real-world music streaming application.

## 🚀 Features

### Core Data Structures & Algorithms
- **📋 Playlist Engine** - Doubly Linked Lists for O(1) insertion/deletion
- **⏯️ Playback History** - Stack (LIFO) for undo functionality  
- **⭐ Song Rating System** - Binary Search Tree for O(log n) rating-based search
- **🔍 Instant Song Lookup** - HashMap for O(1) song retrieval
- **🔄 Advanced Sorting** - Multiple algorithms (Merge, Quick, Heap) with performance comparison
- **📊 Real-time Analytics** - Live dashboard with system optimization

### Specialized Features (NEW)
- **🚫 Artist Blocklist** - HashSet implementation for O(1) artist filtering across all playlists
- **📏 Duration Visualizer** - Min/Max Heap tracking with real-time aggregation for playlist analytics

### Engineering Highlights
- **Type Safety** - Full type annotations with Python 3.11+
- **Modular Architecture** - Clean separation of concerns
- **Performance Optimized** - Time/space complexity analysis for all operations
- **Comprehensive Testing** - Built-in demonstration and validation
- **Memory Efficient** - Optimized data structures with minimal overhead
- **Real-time Sync** - Synchronized operations across all components

## 📁 Project Structure

```
PlayWise/
├── 📄 main.py                    # Main demonstration & testing suite
├── 🎵 song.py                    # Song data model with metadata
├── 📋 playlist_engine.py         # Doubly linked list implementation
├── ⏯️ playback_history.py        # Stack-based playback history
├── ⭐ song_rating_tree.py        # Binary search tree for ratings
├── 🔍 song_lookup.py             # HashMap for instant song access
├── 🔄 playlist_sorter.py         # Multiple sorting algorithms
├── 📊 system_snapshot.py         # Real-time analytics dashboard
├── 🎛️ playwise_engine.py         # Main integration engine
├── � artist_blocklist.py        # HashSet-based artist filtering
├── 📏 duration_visualizer.py     # Min/Max heap duration analytics
├── 🎯 specialized_features_demo.py # Specialized features demonstration
├── �📚 TECHNICAL_DESIGN_DOC.md    # Detailed technical documentation
└── 📖 README.md                  # This file
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.11 or higher
- Git (for cloning)

### Quick Start
```bash
# Clone the repository
git clone https://github.com/your-username/playwise-engine.git
cd playwise-engine

# Run the complete demonstration
python main.py

# Run specialized features demonstration
python specialized_features_demo.py
```

### Dependencies
This project uses only Python standard library - no external dependencies required!

## 💻 Usage

### Basic Example
```python
from playwise_engine import PlayWiseEngine
from playlist_sorter import SortCriteria, SortOrder

# Initialize the engine
engine = PlayWiseEngine("My Music Engine")

# Create a playlist
playlist_id = engine.create_playlist("My Favorites")

# Add songs
song_id = engine.add_song_to_playlist(
    playlist_id, 
    "Bohemian Rhapsody", 
    "Queen", 
    355
)

# Rate the song
engine.rate_song(song_id, 5)

# Play the song
engine.play_song(playlist_id, 0)

# Sort playlist by rating
engine.sort_playlist(playlist_id, SortCriteria.RATING, SortOrder.DESCENDING)

# Block an artist (specialized feature)
engine.block_artist("Problematic Artist", "Inappropriate content")

# Get duration analytics (specialized feature)
duration_summary = engine.get_playlist_duration_summary(playlist_id)
print(f"Total duration: {duration_summary['total_duration_formatted']}")

# Get analytics
stats = engine.get_system_statistics()
print(f"Total songs: {stats['playlists']['total_songs']}")
```

### Advanced Features
```python
# Search for songs (O(1) lookup)
songs = engine.search_songs_by_title("Bohemian")

# Get top-rated songs
top_songs = engine.get_top_rated_songs(10)

# Undo last played song
undone_song = engine.undo_last_play()

# Compare sorting algorithm performance
results = engine.compare_sort_algorithms(playlist_id, SortCriteria.TITLE)

# Export system dashboard
dashboard = engine.get_dashboard_data()

# Get blocked artists list (specialized feature)
blocked_artists = engine.get_blocked_artists()

# Find songs by duration range (specialized feature)
short_songs = engine.find_songs_by_duration_range(0, 180)  # Songs under 3 minutes
```

## 📊 Performance Analysis

| Operation | Data Structure | Time Complexity | Space Complexity |
|-----------|---------------|-----------------|------------------|
| Add Song to Playlist | Doubly Linked List | O(1) append, O(n) position | O(1) |
| Delete Song | Doubly Linked List | O(n) | O(1) |
| Play Song | Stack | O(1) | O(1) |
| Undo Play | Stack | O(1) | O(1) |
| Rate Song | Binary Search Tree | O(log n) average | O(1) |
| Find by Rating | Binary Search Tree | O(log n) average | O(h) |
| Lookup Song | HashMap | O(1) average | O(1) |
| Sort Playlist | Various | O(n log n) | O(n) - O(1) |
| **Block Artist** | **HashSet** | **O(1)** | **O(1)** |
| **Check Blocked** | **HashSet** | **O(1)** | **O(1)** |
| **Add to Duration Tracker** | **Min/Max Heap** | **O(log n)** | **O(1)** |
| **Get Shortest/Longest Song** | **Min/Max Heap** | **O(1)** | **O(1)** |

## 🎯 Data Structures Deep Dive

### 1. Doubly Linked List (Playlist Engine)
- **Purpose**: Dynamic playlist management with efficient insertion/deletion
- **Advantages**: O(1) operations at any position with node reference
- **Use Case**: Song reordering, playlist manipulation

### 2. Stack (Playback History)
- **Purpose**: LIFO undo functionality for played songs
- **Advantages**: Perfect for "back" button functionality
- **Use Case**: Undo last play, recent history tracking

### 3. Binary Search Tree (Song Ratings)
- **Purpose**: Organize songs by rating for quick retrieval
- **Advantages**: O(log n) search, maintains sorted order
- **Use Case**: "Show me all 5-star songs", top-rated recommendations

### 4. HashMap (Song Lookup)
- **Purpose**: Instant song access by ID or title
- **Advantages**: O(1) average case lookup, multiple indexing
- **Use Case**: Search functionality, quick song retrieval

### 5. HashSet (Artist Blocklist) - NEW
- **Purpose**: Efficient artist filtering across all playlists
- **Advantages**: O(1) membership checking, automatic content filtering
- **Use Case**: Content moderation, user preferences, parental controls

### 6. Min/Max Heap (Duration Visualizer) - NEW
- **Purpose**: Real-time tracking of song duration extremes
- **Advantages**: O(1) access to shortest/longest songs, O(log n) updates
- **Use Case**: Playlist optimization, duration analytics, smart recommendations

## 🔄 Sorting Algorithms

### Implemented Algorithms
1. **Merge Sort** - Stable, O(n log n) guaranteed, O(n) space
2. **Quick Sort** - In-place, O(n log n) average, O(log n) space
3. **Heap Sort** - O(n log n) guaranteed, O(1) space
4. **Hybrid Sort** - Adaptive algorithm selection based on data characteristics

### Performance Comparison
The engine includes built-in performance comparison tools:
```python
results = engine.compare_sort_algorithms(playlist_id, SortCriteria.DURATION)
# Returns timing, comparison count, and memory usage for each algorithm
```

## 📈 Real-time Analytics Dashboard

### Available Metrics
- **System Statistics**: Uptime, total operations, memory usage
- **Playlist Analytics**: Song count, average duration, rating distribution
- **User Behavior**: Play history, most played songs, listening patterns
- **Performance Metrics**: Algorithm efficiency, cache hit rates

### Dashboard Export
```python
dashboard_data = engine.get_dashboard_data()
# Exports comprehensive JSON with all system metrics
```

## 🧪 Testing & Validation

### Run Complete Test Suite
```bash
python main.py
```

### Test Coverage
- ✅ Playlist operations (add, delete, move, reverse)
- ✅ Playback history (play, undo, recent plays)
- ✅ Rating system (rate, search by rating, top songs)
- ✅ Song lookup (by ID, title, artist, partial match)
- ✅ Sorting algorithms (all algorithms, multiple criteria)
- ✅ System analytics (statistics, dashboard, optimization)
- ✅ **Artist blocklist (block, unblock, filtering during operations)**
- ✅ **Duration visualization (extremes, statistics, distribution)**

## 🏗️ Architecture Design

### Modular Components
Each component is designed as an independent module with clear interfaces:

1. **song.py** - Base data model
2. **playlist_engine.py** - Playlist management
3. **playback_history.py** - History tracking
4. **song_rating_tree.py** - Rating system
5. **song_lookup.py** - Search functionality
6. **playlist_sorter.py** - Sorting algorithms
7. **system_snapshot.py** - Analytics engine
8. **playwise_engine.py** - Main orchestrator

### Integration Benefits
- **Loose Coupling**: Components can be used independently
- **High Cohesion**: Each module has a single responsibility
- **Extensibility**: Easy to add new features or algorithms
- **Testability**: Each component can be tested in isolation

## 🚀 Performance Optimization

### Built-in Optimizations
- **Memory Pool**: Efficient node allocation for linked lists
- **Cache System**: LRU cache for frequently accessed songs
- **Lazy Loading**: Deferred computation for expensive operations
- **Batch Operations**: Optimized bulk operations
- **Index Synchronization**: Real-time sync between data structures

### System Optimization
```python
# Run built-in system optimization
results = engine.optimize_system()
print(f"Performance improved: {results['performance_improved']}")
```

## 📚 Documentation

### Technical Documentation
See [TECHNICAL_DESIGN_DOC.md](TECHNICAL_DESIGN_DOC.md) for:
- Detailed algorithm analysis
- Memory usage patterns
- Scalability considerations
- Implementation decisions
- Future enhancement roadmap

### Code Documentation
All functions include:
- Time complexity analysis
- Space complexity analysis
- Parameter descriptions
- Return value specifications
- Usage examples

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes with proper type annotations
4. Add tests for new functionality
5. Run the test suite: `python main.py`
6. Submit a pull request

### Coding Standards
- **Type Annotations**: All functions must include type hints
- **Complexity Analysis**: Document time/space complexity
- **Error Handling**: Comprehensive exception handling
- **Documentation**: Docstrings for all public functions
- **Testing**: Include test cases for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎯 Use Cases & Applications

### Educational
- **Data Structures Course**: Demonstrates real-world DS implementations
- **Algorithm Analysis**: Performance comparison and optimization
- **Software Engineering**: Modular design and architecture patterns

### Commercial
- **Music Streaming**: Core engine for playlist management
- **Recommendation Systems**: Rating-based song suggestions
- **Analytics Platform**: Real-time user behavior tracking
- **API Backend**: RESTful service for music applications

## 🔮 Future Enhancements

### Planned Features
- [ ] **Persistence Layer** - Database integration for data storage
- [ ] **REST API** - Web service endpoints for remote access
- [ ] **Machine Learning** - AI-powered song recommendations
- [ ] **Distributed System** - Multi-node clustering support
- [ ] **Real-time Sync** - Live collaboration on playlists
- [ ] **Advanced Analytics** - Predictive user behavior analysis

### Algorithm Enhancements
- [ ] **Self-Balancing BST** - AVL or Red-Black tree implementation
- [ ] **Advanced Sorting** - Timsort and radix sort algorithms
- [ ] **Graph Algorithms** - Social music network features
- [ ] **Bloom Filters** - Memory-efficient existence checking

## 📞 Support & Contact

- **Issues**: [GitHub Issues](https://github.com/your-username/playwise-engine/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/playwise-engine/discussions)
- **Documentation**: [Technical Design Document](TECHNICAL_DESIGN_DOC.md)

## 🏆 Acknowledgments

This project demonstrates advanced computer science concepts in a practical music streaming context, showcasing the power of well-designed data structures and algorithms in real-world applications.

Built with ❤️ for the PlayWise Hackathon Challenge.

---

**⭐ Star this repository if you found it helpful!**
