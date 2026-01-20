"""
Recommendation Service
Load models và cung cấp recommendations
"""

import pickle
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import load_npz
from pathlib import Path

class RecommendationService:
    """Service để lấy recommendations từ các models đã train"""
    
    def __init__(self, models_dir='data/models', processed_dir='data/processed'):
        self.models_dir = models_dir
        self.processed_dir = processed_dir
        self.models_loaded = False
        
        # Models và data
        self.tfidf_vectorizer = None
        self.tfidf_matrix = None
        self.news_data = None
        self.news_df = None
        self.news_id_mapping = None
        
        # Collaborative filtering
        self.user_based_model = None
        self.item_based_model = None
        self.item_user_matrix = None
        self.cf_mappings = None
        
        # Load models
        self.load_models()
    
    def load_models(self):
        """Load tất cả models đã train"""
        print("📦 Loading models...")
        
        try:
            # Load Content-Based models
            with open(f"{self.models_dir}/tfidf_vectorizer.pkl", 'rb') as f:
                self.tfidf_vectorizer = pickle.load(f)
            print("   ✅ Loaded TF-IDF vectorizer")
            
            # Load TF-IDF matrix
            self.tfidf_matrix = load_npz(f"{self.models_dir}/tfidf_matrix.npz")
            print("   ✅ Loaded TF-IDF matrix")
            
            # Load news data
            with open(f"{self.models_dir}/news_data.pkl", 'rb') as f:
                self.news_data = pickle.load(f)
            self.news_df = pd.DataFrame(self.news_data)
            print("   ✅ Loaded news data")
            
            # Load news ID mapping
            with open(f"{self.models_dir}/news_id_mapping.pkl", 'rb') as f:
                self.news_id_mapping = pickle.load(f)
            print("   ✅ Loaded news ID mapping")
            
            # Load Collaborative Filtering models
            try:
                with open(f"{self.models_dir}/user_based_cf.pkl", 'rb') as f:
                    self.user_based_model = pickle.load(f)
                print("   ✅ Loaded User-Based CF model")
                
                with open(f"{self.models_dir}/item_based_cf.pkl", 'rb') as f:
                    self.item_based_model, self.item_user_matrix = pickle.load(f)
                print("   ✅ Loaded Item-Based CF model")
                
                with open(f"{self.models_dir}/cf_mappings.pkl", 'rb') as f:
                    self.cf_mappings = pickle.load(f)
                print("   ✅ Loaded CF mappings")
            except FileNotFoundError:
                print("   ⚠️  Collaborative Filtering models not found")
            
            self.models_loaded = True
            print("✅ All models loaded successfully!")
            
        except Exception as e:
            print(f"❌ Error loading models: {e}")
            raise
    
    # ==========================================
    # CONTENT-BASED RECOMMENDATIONS
    # ==========================================
    
    def get_content_based_recommendations(self, news_id, top_n=10):
        """
        Lấy recommendations dựa trên content similarity
        
        Args:
            news_id: ID của bài báo
            top_n: Số lượng recommendations
        
        Returns:
            List of dicts với news info và similarity score
        """
        try:
            # Tìm index của news
            if news_id not in self.news_id_mapping:
                return []
            
            idx = self.news_id_mapping[news_id]
            
            # Tính similarity on-demand
            news_vector = self.tfidf_matrix[idx:idx+1]
            similarities = cosine_similarity(news_vector, self.tfidf_matrix).flatten()
            
            # Lấy top N (bỏ chính nó)
            top_indices = similarities.argsort()[-top_n-1:-1][::-1]
            top_scores = similarities[top_indices]
            
            # Build results
            results = []
            for i, (idx, score) in enumerate(zip(top_indices, top_scores)):
                news_row = self.news_df.iloc[idx]
                results.append({
                    'rank': i + 1,
                    'news_id': news_row['news_id'],
                    'title': news_row['title'],
                    'category': news_row['category'],
                    'subcategory': news_row.get('subcategory', ''),
                    'score': float(score),
                    'method': 'content-based'
                })
            
            return results
        
        except Exception as e:
            print(f"Error in content-based recommendations: {e}")
            return []
    
    # ==========================================
    # COLLABORATIVE FILTERING RECOMMENDATIONS
    # ==========================================
    
    def get_collaborative_recommendations(self, user_id, top_n=10):
        """
        Lấy recommendations dựa trên collaborative filtering
        
        Args:
            user_id: ID của user
            top_n: Số lượng recommendations
        
        Returns:
            List of dicts với news info
        """
        if not self.user_based_model or not self.cf_mappings:
            return []
        
        try:
            user_to_idx = self.cf_mappings['user_to_idx']
            news_to_idx = self.cf_mappings['news_to_idx']
            idx_to_news = self.cf_mappings['idx_to_news']
            
            if user_id not in user_to_idx:
                return []
            
            user_idx = user_to_idx[user_id]
            
            # Load user-item matrix
            interactions_df = pd.read_csv(f"{self.processed_dir}/mind_interactions.csv")
            clicked_df = interactions_df[interactions_df['clicked'] == 1]
            
            # Create sparse matrix
            from scipy.sparse import csr_matrix
            n_users = len(user_to_idx)
            n_news = len(news_to_idx)
            
            clicked_df['user_idx'] = clicked_df['user_id'].map(user_to_idx)
            clicked_df['news_idx'] = clicked_df['news_id'].map(news_to_idx)
            clicked_df = clicked_df.dropna()
            
            user_item_matrix = csr_matrix(
                (np.ones(len(clicked_df)), 
                 (clicked_df['user_idx'].astype(int), clicked_df['news_idx'].astype(int))),
                shape=(n_users, n_news)
            )
            
            # Find similar users
            distances, indices = self.user_based_model.kneighbors(
                user_item_matrix[user_idx],
                n_neighbors=min(21, n_users)
            )
            
            similar_user_indices = indices.flatten()[1:]
            
            # Get recommendations from similar users
            recommendations = {}
            for similar_user_idx in similar_user_indices:
                news_indices = user_item_matrix[similar_user_idx].nonzero()[1]
                
                for news_idx in news_indices:
                    if user_item_matrix[user_idx, news_idx] > 0:
                        continue
                    
                    if news_idx not in recommendations:
                        recommendations[news_idx] = 0
                    recommendations[news_idx] += 1
            
            # Sort và lấy top N
            sorted_recs = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
            top_news_indices = [idx for idx, _ in sorted_recs[:top_n]]
            
            # Build results
            results = []
            for i, news_idx in enumerate(top_news_indices):
                if news_idx not in idx_to_news:
                    continue
                    
                news_id = idx_to_news[news_idx]
                news_row = self.news_df[self.news_df['news_id'] == news_id]
                
                if len(news_row) > 0:
                    news_row = news_row.iloc[0]
                    results.append({
                        'rank': i + 1,
                        'news_id': news_id,
                        'title': news_row['title'],
                        'category': news_row['category'],
                        'subcategory': news_row.get('subcategory', ''),
                        'method': 'collaborative'
                    })
            
            return results
        
        except Exception as e:
            print(f"Error in collaborative recommendations: {e}")
            return []
    
    # ==========================================
    # HYBRID RECOMMENDATIONS
    # ==========================================
    
    def get_hybrid_recommendations(self, user_id, user_history, top_n=10, 
                                   content_weight=0.4, collab_weight=0.6):
        """
        Kết hợp Content-Based và Collaborative Filtering
        
        Args:
            user_id: ID của user
            user_history: List các news_id user đã đọc
            top_n: Số lượng recommendations
            content_weight: Trọng số cho content-based
            collab_weight: Trọng số cho collaborative
        
        Returns:
            List of recommendations
        """
        all_recommendations = {}
        
        # Get collaborative recommendations
        collab_recs = self.get_collaborative_recommendations(user_id, top_n=20)
        for rec in collab_recs:
            news_id = rec['news_id']
            all_recommendations[news_id] = {
                **rec,
                'score': collab_weight * (20 - rec['rank']) / 20
            }
        
        # Get content-based recommendations từ history
        if user_history:
            for hist_news_id in user_history[-3:]:  # Lấy 3 bài gần nhất
                content_recs = self.get_content_based_recommendations(hist_news_id, top_n=10)
                for rec in content_recs:
                    news_id = rec['news_id']
                    score = content_weight * rec['score']
                    
                    if news_id in all_recommendations:
                        all_recommendations[news_id]['score'] += score
                    else:
                        all_recommendations[news_id] = {
                            **rec,
                            'score': score,
                            'method': 'hybrid'
                        }
        
        # Sort by score
        sorted_recs = sorted(
            all_recommendations.values(), 
            key=lambda x: x['score'], 
            reverse=True
        )
        
        # Re-rank
        for i, rec in enumerate(sorted_recs[:top_n]):
            rec['rank'] = i + 1
        
        return sorted_recs[:top_n]
    
    # ==========================================
    # UTILITY FUNCTIONS
    # ==========================================
    
    def get_news_by_category(self, category, top_n=10):
        """Lấy news theo category"""
        category_news = self.news_df[self.news_df['category'] == category]
        sampled = category_news.sample(min(top_n, len(category_news)))
        
        results = []
        for _, row in sampled.iterrows():
            results.append({
                'news_id': row['news_id'],
                'title': row['title'],
                'category': row['category'],
                'subcategory': row.get('subcategory', '')
            })
        
        return results
    
    def get_trending_news(self, top_n=10):
        """
        Lấy trending news
        Trong thực tế nên dựa vào click count, views, etc.
        Ở đây random sample để demo
        """
        # Có thể load từ interaction data để tính trending
        # Ở đây đơn giản là random sample
        sampled = self.news_df.sample(min(top_n, len(self.news_df)))
        
        results = []
        for i, (_, row) in enumerate(sampled.iterrows(), 1):
            results.append({
                'rank': i,
                'news_id': row['news_id'],
                'title': row['title'],
                'category': row['category'],
                'subcategory': row.get('subcategory', '')
            })
        
        return results
    
    def get_all_categories(self):
        """Lấy danh sách tất cả categories"""
        categories = self.news_df['category'].value_counts().to_dict()
        return [{'category': cat, 'count': count} 
                for cat, count in categories.items()]
    
    def search_news(self, query, top_n=20):
        """
        Tìm kiếm news theo keyword
        
        Args:
            query: Search query
            top_n: Số kết quả
        
        Returns:
            List of matching news
        """
        query = query.lower()
        
        # Simple search in title
        matching = self.news_df[
            self.news_df['title'].str.lower().str.contains(query, na=False)
        ]
        
        results = []
        for _, row in matching.head(top_n).iterrows():
            results.append({
                'news_id': row['news_id'],
                'title': row['title'],
                'category': row['category'],
                'subcategory': row.get('subcategory', '')
            })
        
        return results


# Singleton instance
_recommendation_service = None

def get_recommendation_service():
    """Get singleton instance of RecommendationService"""
    global _recommendation_service
    if _recommendation_service is None:
        _recommendation_service = RecommendationService()
    return _recommendation_service