"""
Run script for Flask application
"""

import sys
from pathlib import Path

# Add current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from backend.app import app
from backend.config.config import Config

if __name__ == '__main__':
    print("🚀 Starting News Recommendation API...")
    print(f"📡 Server running on http://localhost:{Config.API_PORT}")
    print(f"🔧 Debug mode: {Config.DEBUG}")
    print("\n📚 Available endpoints:")
    print("   GET  / - API info")
    print("   GET  /api/health - Health check")
    print("   GET  /api/news - Get all news")
    print("   GET  /api/trending - Trending news")
    print("   GET  /api/categories - All categories")
    
    app.run(
        host='0.0.0.0',
        port=Config.API_PORT,
        debug=Config.DEBUG
    )