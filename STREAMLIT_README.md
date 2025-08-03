# PlayWise Streamlit Web Application 🎵

A comprehensive web interface for the PlayWise music playlist management engine, built with **Streamlit** to showcase advanced data structures and algorithms in action.

## 🌟 Features Overview

### Core Data Structures & Algorithms
- **📋 Playlist Management** - Doubly Linked Lists for O(1) insertions/deletions
- **⏯️ Playback History** - Stack (LIFO) for undo functionality with O(1) operations
- **⭐ Song Rating System** - Binary Search Tree for O(log n) rating operations
- **🔍 Song Search & Lookup** - HashMap for O(1) average case search
- **🔄 Sorting Algorithms** - Multiple algorithms (Merge, Quick, Heap, Hybrid) with performance comparison
- **🚫 Artist Blocklist** - HashSet for O(1) content filtering
- **📊 Duration Analytics** - Min/Max Heaps for O(1) extreme value access
- **📈 System Analytics** - Real-time performance monitoring and optimization

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- All PlayWise engine modules (included in the project)

### Installation

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   streamlit run app.py
   ```

3. **Access the web interface:**
   Open your browser and navigate to `http://localhost:8501`

## 📱 Application Interface

### 🏠 Dashboard
- **System Overview:** Real-time metrics and key performance indicators
- **Feature Cards:** Visual overview of all data structures and their complexities
- **Quick Actions:** Direct navigation to core features
- **Performance Metrics:** Live monitoring of operations and efficiency

### 📋 Playlist Management
- **Create Playlists:** Dynamic playlist creation with unique IDs
- **Add Songs:** Real-time song addition with artist blocklist filtering
- **Manage Content:** Move, remove, and reorder songs with visual feedback
- **Playlist Operations:** Reverse playlists, set current playlist
- **Visual Display:** Interactive tables showing all playlist contents

### ⏯️ Playback History
- **History Tracking:** View all played songs in LIFO order
- **Undo Functionality:** Remove last played songs from history
- **Statistics:** Listening time, unique artists, play counts
- **Visualizations:** Artist distribution charts and play patterns

### ⭐ Song Rating System
- **Rate Songs:** 1-5 star rating system with BST organization
- **Browse by Rating:** Tabbed interface for each rating level
- **Top Rated:** Leaderboard of highest-rated songs
- **Rating Analytics:** Distribution charts and statistics

### 🔍 Song Search & Lookup
- **Multiple Search Types:** Exact title, partial title, artist, and ID search
- **Performance Testing:** Real-time demonstration of O(1) lookup speed
- **Search Statistics:** Cache hit rates and system performance metrics
- **Quick Examples:** One-click search examples from existing songs

### 🔄 Sorting Algorithms
- **Algorithm Selection:** Choose from Merge, Quick, Heap, or Hybrid sort
- **Sort Criteria:** Title, artist, duration, rating, or play count
- **Performance Comparison:** Side-by-side algorithm performance analysis
- **Complexity Analysis:** Detailed explanation of each algorithm's characteristics
- **Real-time Sorting:** Watch algorithms sort your playlists live

### 🚫 Artist Blocklist
- **Block Management:** Add/remove artists from HashSet-based blocklist
- **Batch Operations:** Block multiple artists simultaneously
- **Filtering Statistics:** Track how many songs were automatically filtered
- **Test Interface:** Check if specific artists are blocked
- **Automatic Integration:** Seamless filtering across all playlist operations

### 📊 Duration Analytics
- **Heap-based Tracking:** Real-time min/max song duration tracking
- **Extreme Values:** Instant access to shortest and longest songs
- **Statistical Analysis:** Mean, median, standard deviation calculations
- **Distribution Charts:** Visual breakdown of duration ranges
- **Playlist Comparison:** Compare duration statistics across playlists
- **Range Search:** Find songs within specific duration ranges

### 📈 System Analytics
- **Performance Dashboard:** Comprehensive system monitoring
- **Memory Usage:** Visual breakdown of component memory consumption
- **Operation Tracking:** Real-time operation counting and timing
- **Optimization Tools:** System cleanup and performance enhancement
- **Data Export:** Download complete analytics as JSON

## 🎯 Key Technical Highlights

### Performance Optimization
- **O(1) Operations:** Artist blocking, song lookup, playlist operations
- **O(log n) Operations:** Song rating, duration heap operations, sorting algorithms
- **Memory Efficiency:** Optimized data structures with minimal overhead
- **Real-time Updates:** Live performance monitoring and statistics

### User Experience
- **Responsive Design:** Works on desktop, tablet, and mobile devices
- **Interactive Visualizations:** Plotly charts for data analysis
- **Real-time Feedback:** Immediate success/error messages
- **Intuitive Navigation:** Sidebar-based navigation with status indicators
- **Professional Styling:** Custom CSS for enhanced visual appeal

### Data Structure Integration
- **Seamless Integration:** All data structures work together harmoniously
- **Automatic Synchronization:** Changes propagate across all components
- **Error Handling:** Robust error checking and user feedback
- **Performance Tracking:** Built-in operation counting and timing

## 🏗️ Architecture

### Component Structure
```
app.py (Main Streamlit Application)
├── Dashboard
├── Playlist Management (Doubly Linked Lists)
├── Playback History (Stack)
├── Song Rating System (Binary Search Tree)
├── Song Search & Lookup (HashMap)
├── Sorting Algorithms (Multiple)
├── Artist Blocklist (HashSet)
├── Duration Analytics (Min/Max Heaps)
└── System Analytics (Real-time Monitoring)
```

### Data Flow
1. **User Input** → Streamlit Interface
2. **Interface** → PlayWise Engine
3. **Engine** → Data Structure Operations
4. **Results** → Real-time Visual Feedback
5. **Analytics** → Performance Monitoring

## 🔧 Customization

### Adding New Features
1. **Create new page function** in `app.py`
2. **Add navigation entry** in the sidebar
3. **Integrate with PlayWise engine** for data operations
4. **Add visualizations** using Plotly

### Styling Customization
- Modify the CSS in the `st.markdown()` sections
- Adjust color schemes and layout
- Customize chart themes and appearance

### Performance Tuning
- Adjust cache settings for better performance
- Optimize data loading and display
- Configure automatic refresh intervals

## 🧪 Testing the Application

### Sample Workflow
1. **Start** → Access Dashboard for system overview
2. **Create Playlist** → Add your first playlist
3. **Add Songs** → Populate with sample music data
4. **Test Blocking** → Block an artist and see filtering in action
5. **Rate Songs** → Add ratings and explore BST organization
6. **Sort Playlist** → Compare algorithm performance
7. **Analyze Duration** → Explore heap-based analytics
8. **Monitor System** → Check performance metrics

### Demo Data
The application works best with sample data. Try creating:
- Multiple playlists with 5-10 songs each
- Songs with varied durations (30s to 600s)
- Different artists (some to block for testing)
- Various ratings for sorting demonstrations

## 📊 Performance Metrics

### Expected Performance
- **Playlist Operations:** Sub-millisecond response times
- **Song Search:** O(1) average case, typically < 1ms
- **Artist Blocking:** Instant filtering with HashSet lookup
- **Duration Queries:** O(1) min/max access from heaps
- **Sorting:** O(n log n) with visual progress tracking

### Scalability
- **Songs:** Tested with 1000+ songs per playlist
- **Playlists:** Supports hundreds of playlists
- **History:** Configurable history size (default: 100 songs)
- **Blocklist:** Unlimited artist blocking capacity

## 🤝 Contributing

### Development Setup
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `streamlit run app.py`
4. Make your changes and test thoroughly

### Code Style
- Follow PEP 8 Python style guidelines
- Add type hints where applicable
- Include docstrings for new functions
- Maintain consistent error handling

## 📄 License

This project is part of the PlayWise Hackathon Case Study and is for educational purposes.

## 🙋‍♂️ Support

For questions or issues:
1. Check the application logs in the terminal
2. Verify all PlayWise engine modules are present
3. Ensure all dependencies are installed correctly
4. Test with simple sample data first

---

**Built with ❤️ using Streamlit and advanced data structures**

*Demonstrating the power of efficient algorithms in real-world applications*
