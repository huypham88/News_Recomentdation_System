"""
Configuration for News Recommendation System
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Base configuration"""
    
    # Project root
    BASE_DIR = Path(__file__).parent.parent.parent
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///news_recommendation.db')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # API Settings
    API_PORT = int(os.getenv('API_PORT', 5000))
    DEBUG = os.getenv('DEBUG', 'True') == 'True'
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-this')
    
    # CORS
    CORS_ORIGINS = os.getenv('FRONTEND_URL', 'http://localhost:5173')
    
    # MIND Dataset Paths
    MIND_TRAIN_DIR = os.getenv('MIND_TRAIN_DIR', 'data/raw/MINDsmall_train')
    MIND_DEV_DIR = os.getenv('MIND_DEV_DIR', 'data/raw/MINDsmall_dev')
    PROCESSED_DATA_DIR = os.getenv('PROCESSED_DATA_DIR', 'data/processed')
    MODELS_DIR = os.getenv('MODELS_DIR', 'data/models')
    
    # Model Paths
    CONTENT_MODEL_PATH = os.getenv('CONTENT_MODEL_PATH', 'data/models/content_based_model.pkl')
    COLLAB_MODEL_PATH = os.getenv('COLLAB_MODEL_PATH', 'data/models/collaborative_model.pkl')
    TFIDF_VECTORIZER_PATH = os.getenv('TFIDF_VECTORIZER_PATH', 'data/models/tfidf_vectorizer.pkl')
    
    # Recommendation Settings
    NUM_RECOMMENDATIONS = int(os.getenv('NUM_RECOMMENDATIONS', 10))
    MIN_USER_HISTORY = int(os.getenv('MIN_USER_HISTORY', 3))
    
    # Content-Based Settings
    TFIDF_MAX_FEATURES = 10000
    TFIDF_MIN_DF = 2
    TFIDF_MAX_DF = 0.8
    
    # Collaborative Filtering Settings
    N_FACTORS = 50  # For Matrix Factorization
    N_NEIGHBORS = 20  # For KNN
    
    # Hybrid Model Weights
    CONTENT_WEIGHT = 0.4
    COLLAB_WEIGHT = 0.6
