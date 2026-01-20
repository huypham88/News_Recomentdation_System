"""
Main Flask Application for News Recommendation System
"""

from flask import Flask, jsonify
from flask_cors import CORS
from backend.config.config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Enable CORS
CORS(app, origins=app.config['CORS_ORIGINS'])

# Health check endpoint
@app.route('/api/health', methods=['GET'])
def health_check():
    """API health check"""
    return jsonify({
        'status': 'healthy',
        'message': 'News Recommendation API is running!',
        'version': '1.0.0'
    }), 200

# Main route
@app.route('/')
def index():
    return jsonify({
        'message': 'News Recommendation System API',
        'version': '1.0.0',
        'dataset': 'MIND (Microsoft News Dataset)',
        'endpoints': {
            'health': '/api/health',
            'news': '/api/news',
            'news_detail': '/api/news/:id',
            'content_recommendations': '/api/recommendations/content/:news_id',
            'collaborative_recommendations': '/api/recommendations/collaborative/:user_id',
            'hybrid_recommendations': '/api/recommendations/hybrid (POST)',
            'trending': '/api/trending',
            'categories': '/api/categories',
            'search': '/api/search?q=keyword',
            'click': '/api/click (POST)'
        }
    })

# Import and register blueprints
try:
    from backend.routes.api_routes import news_bp, recommendation_bp
    app.register_blueprint(news_bp)
    app.register_blueprint(recommendation_bp)
    print("✅ Routes registered successfully")
except ImportError as e:
    print(f"⚠️  Routes not registered: {e}")

if __name__ == '__main__':
    print("🚀 Starting News Recommendation API...")
    print(f"📡 Server running on http://localhost:{app.config['API_PORT']}")
    print(f"🔧 Debug mode: {app.config['DEBUG']}")
    print("\n📚 Available endpoints:")
    print("   GET  / - API info")
    print("   GET  /api/health - Health check")
    print("   GET  /api/news - Get all news")
    print("   GET  /api/news/:id - Get news detail")
    print("   GET  /api/recommendations/content/:news_id - Content-based recs")
    print("   GET  /api/recommendations/collaborative/:user_id - Collaborative recs")
    print("   POST /api/recommendations/hybrid - Hybrid recs")
    print("   GET  /api/trending - Trending news")
    print("   GET  /api/categories - All categories")
    print("   GET  /api/search?q=keyword - Search news")
    
    app.run(
        host='0.0.0.0',
        port=app.config['API_PORT'],
        debug=app.config['DEBUG']
    )
