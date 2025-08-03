# PlayWise Streamlit Application - User Guide 📖

## Table of Contents
1. [Getting Started](#getting-started)
2. [Dashboard Overview](#dashboard-overview)
3. [Feature Guide](#feature-guide)
4. [Data Structures in Action](#data-structures-in-action)
5. [Performance Testing](#performance-testing)
6. [Troubleshooting](#troubleshooting)
7. [Advanced Features](#advanced-features)

## Getting Started 🚀

### Quick Launch Options

**Option 1: Automatic Setup (Recommended)**
- **Windows:** Double-click `start_app.bat` or `start_app.ps1`
- The script will automatically install dependencies and launch the app

**Option 2: Manual Setup**
```bash
pip install -r requirements.txt
streamlit run app.py
```

**Option 3: Python Launcher**
```bash
python launch_app.py
```

### First Time Setup

1. **Launch the application** using any method above
2. **Access the web interface** at `http://localhost:8501`
3. **Load demo data** by clicking "🎭 Load Demo Data" on the dashboard
4. **Explore features** using the sidebar navigation

## Dashboard Overview 📊

### System Status (Sidebar)
- **Total Playlists:** Number of created playlists
- **Total Songs:** Songs across all playlists  
- **Total Operations:** Count of all engine operations
- **Blocked Artists:** Number of artists in blocklist
- **Uptime:** How long the engine has been running

### Quick Actions
- **🆕 Create Playlist:** Jump to playlist creation
- **🎵 Add Songs:** Go to song management
- **🔍 Search Songs:** Access search interface
- **📊 View Analytics:** Open analytics dashboard
- **🎭 Load Demo Data:** Populate with sample data

## Feature Guide 🎯

### 📋 Playlist Management (Doubly Linked Lists)

**Key Operations:**
- **Create Playlist:** O(1) operation to create new playlist
- **Add Songs:** O(n) for position-specific insertion, O(1) for append
- **Remove Songs:** O(n) operation to remove by index
- **Move Songs:** O(n) operation to reposition songs
- **Reverse Playlist:** O(n) operation to reverse order

**Best Practices:**
- Use descriptive playlist names
- Add songs with realistic durations (30s - 600s)
- Test the move and reverse operations
- Notice how operations maintain playlist integrity

### ⏯️ Playback History (Stack - LIFO)

**Key Features:**
- **Play Songs:** Automatically adds to history stack
- **Undo Play:** Removes last played song (LIFO behavior)
- **View History:** See recent plays in reverse chronological order
- **Statistics:** Track listening patterns and totals

**Demo Workflow:**
1. Play several songs from different playlists
2. Notice how history builds up (newest first)
3. Use "Undo Last Play" to remove recent entries
4. Observe LIFO (Last In, First Out) behavior

### ⭐ Song Rating System (Binary Search Tree)

**Features:**
- **Rate Songs:** 1-5 star rating system
- **Browse by Rating:** Organized tabs for each rating level
- **Top Rated:** Leaderboard of highest-rated songs
- **Search by Rating:** O(log n) retrieval by rating value

**Demo Steps:**
1. Rate various songs with different star levels
2. Browse the rating tabs to see organization
3. Check "Top Rated Songs" section
4. Notice how BST maintains sorted order

### 🔍 Song Search & Lookup (HashMap)

**Search Types:**
- **🎯 Exact Title:** O(1) lookup for exact matches
- **🔍 Partial Title:** O(n) scan for substring matches
- **🎤 Artist Search:** O(n) scan for artist name
- **🆔 Song ID Search:** O(1) direct ID lookup

**Performance Testing:**
- Use "🧪 Test Search Performance" to see O(1) speed
- Try different search types to compare performance
- Notice cache hit rate improvements over time

### 🔄 Sorting Algorithms

**Available Algorithms:**
- **Merge Sort:** O(n log n) guaranteed, stable, O(n) space
- **Quick Sort:** O(n log n) average, in-place, O(log n) space
- **Heap Sort:** O(n log n) guaranteed, in-place, O(1) space  
- **Hybrid Sort:** Adaptive algorithm selection

**Comparison Features:**
- **Real-time Sorting:** Watch algorithms sort your data
- **Performance Comparison:** Side-by-side execution time analysis
- **Complexity Analysis:** Detailed explanations of each algorithm

### 🚫 Artist Blocklist (HashSet)

**Core Operations:**
- **Block Artist:** O(1) addition to HashSet
- **Unblock Artist:** O(1) removal from HashSet
- **Check Status:** O(1) membership testing
- **Batch Operations:** Multiple artists simultaneously

**Integration Points:**
- **Automatic Filtering:** Blocked artists automatically filtered when adding songs
- **Playback Protection:** Cannot play songs from blocked artists
- **Statistics Tracking:** Monitor filtering effectiveness

**Demo Scenario:**
1. Add songs from various artists
2. Block one of the artists
3. Try adding more songs from blocked artist (will be rejected)
4. Try playing blocked artist's existing songs (will be rejected)

### 📊 Duration Analytics (Min/Max Heaps)

**Real-time Tracking:**
- **Shortest Song:** O(1) access via Min Heap
- **Longest Song:** O(1) access via Max Heap
- **Statistics:** Mean, median, standard deviation
- **Distribution:** Visual breakdown of duration ranges

**Advanced Features:**
- **Playlist Comparison:** Compare duration statistics across playlists
- **Range Search:** Find songs within specific duration ranges
- **Performance Optimization:** Heap cleanup and efficiency monitoring

### 📈 System Analytics

**Comprehensive Monitoring:**
- **Performance Dashboard:** Real-time system metrics
- **Memory Usage:** Component-wise memory breakdown
- **Operation Tracking:** Count and timing of all operations
- **Data Export:** Download complete analytics as JSON

## Data Structures in Action 🏗️

### Performance Characteristics

| Data Structure | Operation | Time Complexity | Use Case |
|---|---|---|---|
| Doubly Linked List | Insert/Delete | O(1) at ends, O(n) at position | Playlist management |
| Stack | Push/Pop | O(1) | Playback history |
| Binary Search Tree | Search/Insert | O(log n) average | Song ratings |
| HashMap | Lookup | O(1) average | Song search |
| Heap | Min/Max access | O(1) | Duration extremes |
| HashSet | Membership test | O(1) | Artist blocking |

### Integration Benefits

1. **Seamless Data Flow:** All structures work together
2. **Automatic Synchronization:** Changes propagate across components
3. **Performance Optimization:** Each structure optimized for its use case
4. **Real-time Updates:** Live monitoring of all operations

## Performance Testing 🧪

### Recommended Test Scenarios

**Small Scale (10-20 songs):**
- Basic functionality testing
- Feature exploration
- Algorithm comparison

**Medium Scale (100-200 songs):**
- Performance testing
- Sorting algorithm comparison
- Search efficiency analysis

**Large Scale (500+ songs):**
- Stress testing
- Memory usage analysis
- Optimization effectiveness

### Benchmarking

1. **Load Performance Test Data:** Use demo data loader
2. **Test Search Performance:** 1000 lookups timing
3. **Compare Sort Algorithms:** Performance analysis
4. **Monitor Memory Usage:** Component breakdown
5. **Analyze Heap Efficiency:** Duration tracking optimization

## Troubleshooting 🔧

### Common Issues

**Application Won't Start:**
- Check Python installation (3.8+ required)
- Install dependencies: `pip install -r requirements.txt`
- Verify all .py files are present

**Missing Features:**
- Ensure all PlayWise engine modules are in same directory
- Check for import errors in terminal
- Reload demo data if needed

**Performance Issues:**
- Clear browser cache
- Restart Streamlit application
- Use system optimization tools in analytics section

**Data Issues:**
- Use "🎭 Load Demo Data" to reset with sample data
- Check for blocked artists preventing song addition
- Verify playlist selection is correct

### Debug Mode

Enable debug features in `config.py`:
```python
FEATURES = {
    "show_debug_info": True,
    "show_raw_data": True
}
```

## Advanced Features 🎓

### Custom Configuration

Edit `config.py` to customize:
- Application appearance and colors
- Performance settings
- Feature toggles
- Sample data sets

### Data Export

1. **Navigate to System Analytics**
2. **Click "📤 Export Analytics"**
3. **Download comprehensive JSON report**
4. **Analyze data with external tools**

### Performance Optimization

**Automatic Optimizations:**
- System cleanup in analytics section
- Duration heap optimization
- Cache management
- Memory efficiency improvements

**Manual Optimizations:**
- Adjust config settings
- Clear demo data and reload
- Restart application for fresh state

### Extensibility

**Adding Custom Features:**
1. Create new page function in `app.py`
2. Add navigation entry in sidebar
3. Integrate with PlayWise engine
4. Add visualizations using Plotly

**Custom Data Sources:**
- Modify `demo_data.py` for custom datasets
- Add new sample playlists and songs
- Create scenario-specific test data

---

## Pro Tips 💡

1. **Start with Demo Data:** Always load demo data first for best experience
2. **Test All Features:** Try each data structure's unique operations
3. **Compare Performance:** Use algorithm comparison tools
4. **Monitor System:** Check analytics dashboard regularly
5. **Experiment Safely:** Demo data can be reloaded anytime

## Support Resources 🆘

- **Application Logs:** Check terminal output for errors
- **Demo Data:** Reload anytime to reset state
- **Configuration:** Modify `config.py` for customization
- **Source Code:** All algorithms fully documented

---

**Happy exploring! 🎵 Experience the power of advanced data structures in action.**
