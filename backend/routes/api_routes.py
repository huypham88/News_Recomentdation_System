"""
API Routes for News Recommendation System
"""

from flask import Blueprint, jsonify, request
import pandas as pd

# Create blueprints
news_bp = Blueprint('news', __name__, url_prefix='/api/news')
recommendation_bp = Blueprint('recommendations', __name__, url_prefix='/api')

# Load recommendation service (will be imported from service)
from backend.services.recommendation import get_recommendation_service

# ==========================================
# NEWS ROUTES
# ==========================================

@news_bp.route('/', methods=['GET'])
def get_all_news():
    """
    GET /api/news
    Get all news with pagination
    
    Query params:
        - page: int (default 1)
        - per_page: int (default 20)
        - category: str (optional filter)
    """
    try:
        service = get_recommendation_service()
        
        # Get params
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 20))
        category = request.args.get('category', None)
        
        # Get news data
        news_df = service.news_df.copy()
        
        # Filter by category if provided
        if category:
            news_df = news_df[news_df['category'] == category]
        
        # Pagination
        total = len(news_df)
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        
        news_page = news_df.iloc[start_idx:end_idx]
        
        # Format response
        news_list = []
        for _, row in news_page.iterrows():
            news_list.append({
                'news_id': row['news_id'],
                'title': row['title'],
                'category': row['category'],
                'subcategory': row.get('subcategory', '')
            })
        
        return jsonify({
            'success': True,
            'data': news_list,
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': total,
                'total_pages': (total + per_page - 1) // per_page
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@news_bp.route('/<news_id>', methods=['GET'])
def get_news_detail(news_id):
    """
    GET /api/news/:id
    Get detail of a specific news
    """
    try:
        service = get_recommendation_service()
        
        news_row = service.news_df[service.news_df['news_id'] == news_id]
        
        if len(news_row) == 0:
            return jsonify({
                'success': False,
                'error': 'News not found'
            }), 404
        
        news_row = news_row.iloc[0]
        
        return jsonify({
            'success': True,
            'data': {
                'news_id': news_row['news_id'],
                'title': news_row['title'],
                'category': news_row['category'],
                'subcategory': news_row.get('subcategory', '')
            }
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ==========================================
# RECOMMENDATION ROUTES
# ==========================================

@recommendation_bp.route('/recommendations/content/<news_id>', methods=['GET'])
def get_content_recommendations(news_id):
    """
    GET /api/recommendations/content/:news_id
    Get content-based recommendations for a news
    
    Query params:
        - top_n: int (default 10)
    """
    try:
        service = get_recommendation_service()
        top_n = int(request.args.get('top_n', 10))
        
        recommendations = service.get_content_based_recommendations(news_id, top_n)
        
        return jsonify({
            'success': True,
            'news_id': news_id,
            'method': 'content-based',
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@recommendation_bp.route('/recommendations/collaborative/<user_id>', methods=['GET'])
def get_collaborative_recommendations(user_id):
    """
    GET /api/recommendations/collaborative/:user_id
    Get collaborative filtering recommendations for a user
    
    Query params:
        - top_n: int (default 10)
    """
    try:
        service = get_recommendation_service()
        top_n = int(request.args.get('top_n', 10))
        
        recommendations = service.get_collaborative_recommendations(user_id, top_n)
        
        return jsonify({
            'success': True,
            'user_id': user_id,
            'method': 'collaborative',
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@recommendation_bp.route('/recommendations/hybrid', methods=['POST'])
def get_hybrid_recommendations():
    """
    POST /api/recommendations/hybrid
    Get hybrid recommendations
    
    Body:
        {
            "user_id": "U12345",
            "history": ["N123", "N456", "N789"],
            "top_n": 10
        }
    """
    try:
        service = get_recommendation_service()
        data = request.get_json()
        
        user_id = data.get('user_id')
        history = data.get('history', [])
        top_n = data.get('top_n', 10)
        
        if not user_id:
            return jsonify({
                'success': False,
                'error': 'user_id is required'
            }), 400
        
        recommendations = service.get_hybrid_recommendations(
            user_id, history, top_n
        )
        
        return jsonify({
            'success': True,
            'user_id': user_id,
            'method': 'hybrid',
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@recommendation_bp.route('/trending', methods=['GET'])
def get_trending():
    """
    GET /api/trending
    Get trending news
    
    Query params:
        - top_n: int (default 10)
    """
    try:
        service = get_recommendation_service()
        top_n = int(request.args.get('top_n', 10))
        
        trending = service.get_trending_news(top_n)
        
        return jsonify({
            'success': True,
            'trending': trending
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@recommendation_bp.route('/categories', methods=['GET'])
def get_categories():
    """
    GET /api/categories
    Get all categories with counts
    """
    try:
        service = get_recommendation_service()
        categories = service.get_all_categories()
        
        return jsonify({
            'success': True,
            'categories': categories
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@recommendation_bp.route('/search', methods=['GET'])
def search_news():
    """
    GET /api/search
    Search news by keyword
    
    Query params:
        - q: str (search query)
        - top_n: int (default 20)
    """
    try:
        service = get_recommendation_service()
        query = request.args.get('q', '')
        top_n = int(request.args.get('top_n', 20))
        
        if not query:
            return jsonify({
                'success': False,
                'error': 'Query parameter "q" is required'
            }), 400
        
        results = service.search_news(query, top_n)
        
        return jsonify({
            'success': True,
            'query': query,
            'results': results
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ==========================================
# INTERACTION TRACKING (Optional)
# ==========================================

@recommendation_bp.route('/click', methods=['POST'])
def record_click():
    """
    POST /api/click
    Record user click on news
    
    Body:
        {
            "user_id": "U12345",
            "news_id": "N123",
            "timestamp": "2024-01-01T00:00:00"
        }
    """
    try:
        data = request.get_json()
        
        user_id = data.get('user_id')
        news_id = data.get('news_id')
        
        if not user_id or not news_id:
            return jsonify({
                'success': False,
                'error': 'user_id and news_id are required'
            }), 400
        
        # TODO: Save to database
        # For now, just return success
        
        return jsonify({
            'success': True,
            'message': 'Click recorded'
        }), 200
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500