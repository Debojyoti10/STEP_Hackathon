"""
PlayWise Streamlit Application Launcher
=======================================

Simple launcher script to start the PlayWise web application.
This script handles dependency checking and launches the Streamlit app.

Usage:
    python launch_app.py

Or simply:
    streamlit run app.py
"""

import subprocess
import sys
import os

def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = ['streamlit', 'pandas', 'plotly']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Install them with:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def check_engine_modules():
    """Check if all PlayWise engine modules are present."""
    required_modules = [
        'playwise_engine.py',
        'song.py',
        'playlist_engine.py',
        'playback_history.py',
        'song_rating_tree.py',
        'song_lookup.py',
        'playlist_sorter.py',
        'system_snapshot.py',
        'artist_blocklist.py',
        'duration_visualizer.py'
    ]
    
    missing_modules = []
    
    for module in required_modules:
        if not os.path.exists(module):
            missing_modules.append(module)
    
    if missing_modules:
        print("❌ Missing PlayWise engine modules:")
        for module in missing_modules:
            print(f"   - {module}")
        print("\n💡 Make sure all PlayWise engine files are in the same directory as app.py")
        return False
    
    return True

def launch_streamlit():
    """Launch the Streamlit application."""
    try:
        print("🚀 Launching PlayWise Streamlit Application...")
        print("📱 The app will open in your default web browser")
        print("🌐 URL: http://localhost:8501")
        print("⏹️  Press Ctrl+C to stop the application")
        print("-" * 50)
        
        # Launch Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
        
    except KeyboardInterrupt:
        print("\n\n✅ Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error launching application: {e}")

def main():
    """Main launcher function."""
    print("🎵 PlayWise Streamlit Application Launcher")
    print("=" * 50)
    
    # Check if app.py exists
    if not os.path.exists("app.py"):
        print("❌ app.py not found in current directory")
        print("💡 Make sure you're running this script from the PlayWise project directory")
        return
    
    # Check dependencies
    print("🔍 Checking dependencies...")
    if not check_dependencies():
        return
    
    # Check engine modules
    print("🔍 Checking PlayWise engine modules...")
    if not check_engine_modules():
        return
    
    print("✅ All requirements satisfied!")
    print()
    
    # Launch the application
    launch_streamlit()

if __name__ == "__main__":
    main()
