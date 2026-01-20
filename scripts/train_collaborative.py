"""
Train Collaborative Filtering Model
Sử dụng User-Item Matrix và Matrix Factorization
"""

import pandas as pd
import numpy as np
import pickle
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors

print("=" * 60)
print("COLLABORATIVE FILTERING MODEL")
print("=" * 60)

# ============================================
# PHẦN 1: LOAD DỮ LIỆU
# ============================================

def load_interactions_data(file_path='data/processed/mind_interactions.csv'):
    """Load user-news interactions"""
    print(f"\n📂 Loading interactions data...")
    
    try:
        df = pd.read_csv(file_path)
        print(f"✅ Loaded {len(df):,} interactions")
        print(f"   - Users: {df['user_id'].nunique():,}")
        print(f"   - News: {df['news_id'].nunique():,}")
        print(f"   - Click rate: {df['clicked'].mean()*100:.2f}%")
        return df
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        print("💡 Run 'python scripts/process_mind_data.py' first!")
        return None


# ============================================
# PHẦN 2: DATA PREPARATION
# ============================================

def prepare_interaction_matrix(interactions_df):
    """Chuẩn bị user-item matrix"""
    print("\n🔄 Preparing user-item matrix...")
    
    # Chỉ lấy các interactions có click
    clicked_df = interactions_df[interactions_df['clicked'] == 1].copy()
    
    print(f"   - Positive interactions: {len(clicked_df):,}")
    
    # Create user and news mappings
    unique_users = clicked_df['user_id'].unique()
    unique_news = clicked_df['news_id'].unique()
    
    user_to_idx = {user: idx for idx, user in enumerate(unique_users)}
    news_to_idx = {news: idx for idx, news in enumerate(unique_news)}
    
    idx_to_user = {idx: user for user, idx in user_to_idx.items()}
    idx_to_news = {idx: news for news, idx in news_to_idx.items()}
    
    # Map to indices
    clicked_df['user_idx'] = clicked_df['user_id'].map(user_to_idx)
    clicked_df['news_idx'] = clicked_df['news_id'].map(news_to_idx)
    
    # Create sparse matrix
    n_users = len(unique_users)
    n_news = len(unique_news)
    
    user_item_matrix = csr_matrix(
        (np.ones(len(clicked_df)), 
         (clicked_df['user_idx'], clicked_df['news_idx'])),
        shape=(n_users, n_news)
    )
    
    print(f"✅ Matrix shape: {user_item_matrix.shape}")
    print(f"   - Users: {n_users:,}")
    print(f"   - News: {n_news:,}")
    print(f"   - Sparsity: {(1 - user_item_matrix.nnz / (n_users * n_news)) * 100:.2f}%")
    
    return user_item_matrix, user_to_idx, news_to_idx, idx_to_user, idx_to_news


# ============================================
# PHẦN 3: USER-BASED COLLABORATIVE FILTERING
# ============================================

def train_user_based_cf(user_item_matrix, n_neighbors=20):
    """Train User-Based Collaborative Filtering using KNN"""
    print(f"\n🤖 Training User-Based CF (k={n_neighbors})...")
    
    # Train KNN model
    model = NearestNeighbors(
        n_neighbors=n_neighbors,
        metric='cosine',
        algorithm='brute'
    )
    
    model.fit(user_item_matrix)
    
    print(f"✅ User-Based CF model trained")
    
    return model


def get_user_recommendations_knn(user_id, user_to_idx, news_to_idx, idx_to_news,
                                  user_item_matrix, knn_model, top_n=10):
    """Get recommendations for a user using KNN"""
    
    if user_id not in user_to_idx:
        return []
    
    user_idx = user_to_idx[user_id]
    
    # Find similar users
    distances, indices = knn_model.kneighbors(
        user_item_matrix[user_idx],
        n_neighbors=knn_model.n_neighbors + 1
    )
    
    # Exclude the user itself
    similar_user_indices = indices.flatten()[1:]
    
    # Get news that similar users have clicked
    recommendations = {}
    
    for similar_user_idx in similar_user_indices:
        # Get news clicked by similar user
        news_indices = user_item_matrix[similar_user_idx].nonzero()[1]
        
        for news_idx in news_indices:
            # Skip if current user already clicked this news
            if user_item_matrix[user_idx, news_idx] > 0:
                continue
            
            if news_idx not in recommendations:
                recommendations[news_idx] = 0
            recommendations[news_idx] += 1
    
    # Sort by frequency
    sorted_recs = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
    
    # Get top N
    top_news_indices = [idx for idx, _ in sorted_recs[:top_n]]
    recommended_news_ids = [idx_to_news[idx] for idx in top_news_indices]
    
    return recommended_news_ids


# ============================================
# PHẦN 4: ITEM-BASED COLLABORATIVE FILTERING
# ============================================

def train_item_based_cf(user_item_matrix, n_neighbors=20):
    """Train Item-Based Collaborative Filtering"""
    print(f"\n🤖 Training Item-Based CF (k={n_neighbors})...")
    
    # Transpose to get item-user matrix
    item_user_matrix = user_item_matrix.T
    
    # Train KNN on items
    model = NearestNeighbors(
        n_neighbors=n_neighbors,
        metric='cosine',
        algorithm='brute'
    )
    
    model.fit(item_user_matrix)
    
    print(f"✅ Item-Based CF model trained")
    
    return model, item_user_matrix


def get_similar_news(news_id, news_to_idx, idx_to_news, 
                     item_user_matrix, knn_model, top_n=10):
    """Get similar news using Item-Based CF"""
    
    if news_id not in news_to_idx:
        return []
    
    news_idx = news_to_idx[news_id]
    
    # Find similar items
    distances, indices = knn_model.kneighbors(
        item_user_matrix[news_idx],
        n_neighbors=top_n + 1
    )
    
    # Exclude the item itself
    similar_news_indices = indices.flatten()[1:]
    similar_news_ids = [idx_to_news[idx] for idx in similar_news_indices]
    
    return similar_news_ids


# ============================================
# PHẦN 5: SIMPLE MATRIX FACTORIZATION (SVD-like)
# ============================================

class SimpleMatrixFactorization:
    """Simple Matrix Factorization using gradient descent"""
    
    def __init__(self, n_factors=50, learning_rate=0.01, n_epochs=20, reg_lambda=0.02):
        self.n_factors = n_factors
        self.learning_rate = learning_rate
        self.n_epochs = n_epochs
        self.reg_lambda = reg_lambda
        self.user_factors = None
        self.item_factors = None
    
    def fit(self, interactions, n_users, n_items):
        """Train matrix factorization"""
        print(f"\n🤖 Training Matrix Factorization...")
        print(f"   - Factors: {self.n_factors}")
        print(f"   - Epochs: {self.n_epochs}")
        
        # Initialize factors
        self.user_factors = np.random.normal(0, 0.1, (n_users, self.n_factors))
        self.item_factors = np.random.normal(0, 0.1, (n_items, self.n_factors))
        
        # Training loop
        for epoch in range(self.n_epochs):
            total_loss = 0
            
            for user_idx, news_idx, rating in interactions:
                # Predict
                pred = np.dot(self.user_factors[user_idx], self.item_factors[news_idx])
                error = rating - pred
                
                # Update factors
                self.user_factors[user_idx] += self.learning_rate * (
                    error * self.item_factors[news_idx] - 
                    self.reg_lambda * self.user_factors[user_idx]
                )
                
                self.item_factors[news_idx] += self.learning_rate * (
                    error * self.user_factors[user_idx] - 
                    self.reg_lambda * self.item_factors[news_idx]
                )
                
                total_loss += error ** 2
            
            if (epoch + 1) % 5 == 0:
                rmse = np.sqrt(total_loss / len(interactions))
                print(f"   Epoch {epoch+1}/{self.n_epochs}, RMSE: {rmse:.4f}")
        
        print("✅ Matrix Factorization trained")
    
    def predict(self, user_idx, news_idx):
        """Predict rating"""
        return np.dot(self.user_factors[user_idx], self.item_factors[news_idx])
    
    def recommend(self, user_idx, user_item_matrix, idx_to_news, top_n=10):
        """Get recommendations for a user"""
        # Get all predictions for this user
        user_ratings = np.dot(self.user_factors[user_idx], self.item_factors.T)
        
        # Get news user hasn't interacted with
        interacted_news = user_item_matrix[user_idx].nonzero()[1]
        user_ratings[interacted_news] = -np.inf
        
        # Get top N
        top_indices = np.argsort(user_ratings)[-top_n:][::-1]
        recommended_news_ids = [idx_to_news[idx] for idx in top_indices if idx in idx_to_news]
        
        return recommended_news_ids


# ============================================
# PHẦN 6: EVALUATION
# ============================================

def evaluate_cf_model(interactions_df, user_item_matrix, user_to_idx, 
                      news_to_idx, idx_to_news, knn_model):
    """Đánh giá model với một số metrics"""
    print("\n📈 Evaluating Collaborative Filtering Model...")
    
    # Sample users có ít nhất 5 interactions
    user_interaction_counts = interactions_df.groupby('user_id').size()
    active_users = user_interaction_counts[user_interaction_counts >= 5].index.tolist()
    
    if len(active_users) == 0:
        print("⚠️  Not enough active users for evaluation")
        return {}
    
    sample_users = np.random.choice(active_users, min(50, len(active_users)), replace=False)
    
    coverage_scores = []
    
    for user_id in sample_users:
        try:
            recs = get_user_recommendations_knn(
                user_id, user_to_idx, news_to_idx, idx_to_news,
                user_item_matrix, knn_model, top_n=10
            )
            
            if len(recs) > 0:
                coverage_scores.append(len(recs))
        except:
            continue
    
    print(f"\n✅ Evaluation Results:")
    print(f"   - Sample size: {len(sample_users)}")
    print(f"   - Average recommendations: {np.mean(coverage_scores):.2f}")
    
    return {
        'avg_recommendations': np.mean(coverage_scores)
    }


# ============================================
# PHẦN 7: SAVE MODEL
# ============================================

def save_cf_models(user_based_model, item_based_model, item_user_matrix,
                   user_to_idx, news_to_idx, idx_to_user, idx_to_news,
                   mf_model=None, output_dir='data/models'):
    """Save collaborative filtering models"""
    print(f"\n💾 Saving models to {output_dir}...")
    
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Save User-Based CF
    with open(f"{output_dir}/user_based_cf.pkl", 'wb') as f:
        pickle.dump(user_based_model, f)
    print(f"   ✅ Saved: user_based_cf.pkl")
    
    # Save Item-Based CF
    with open(f"{output_dir}/item_based_cf.pkl", 'wb') as f:
        pickle.dump((item_based_model, item_user_matrix), f)
    print(f"   ✅ Saved: item_based_cf.pkl")
    
    # Save mappings
    mappings = {
        'user_to_idx': user_to_idx,
        'news_to_idx': news_to_idx,
        'idx_to_user': idx_to_user,
        'idx_to_news': idx_to_news
    }
    with open(f"{output_dir}/cf_mappings.pkl", 'wb') as f:
        pickle.dump(mappings, f)
    print(f"   ✅ Saved: cf_mappings.pkl")
    
    # Save MF model if available
    if mf_model:
        with open(f"{output_dir}/matrix_factorization.pkl", 'wb') as f:
            pickle.dump(mf_model, f)
        print(f"   ✅ Saved: matrix_factorization.pkl")
    
    print("\n✅ Models saved successfully!")


# ============================================
# PHẦN 8: DEMO
# ============================================

def demo_cf_recommendations(interactions_df, user_item_matrix, user_to_idx,
                            news_to_idx, idx_to_user, idx_to_news, 
                            user_based_model, n_samples=3):
    """Demo CF recommendations"""
    print("\n" + "=" * 60)
    print("🎯 DEMO COLLABORATIVE FILTERING RECOMMENDATIONS")
    print("=" * 60)
    
    # Sample users có history
    user_counts = interactions_df.groupby('user_id').size()
    active_users = user_counts[user_counts >= 3].index.tolist()
    
    if len(active_users) == 0:
        print("⚠️  No active users found")
        return
    
    sample_users = np.random.choice(active_users, min(n_samples, len(active_users)), replace=False)
    
    for user_id in sample_users:
        print(f"\n👤 User: {user_id}")
        
        # Get user history
        user_history = interactions_df[
            (interactions_df['user_id'] == user_id) & 
            (interactions_df['clicked'] == 1)
        ]['news_id'].tolist()[:5]
        
        print(f"   📖 Recent history: {len(user_history)} articles")
        
        # Get recommendations
        try:
            recs = get_user_recommendations_knn(
                user_id, user_to_idx, news_to_idx, idx_to_news,
                user_item_matrix, user_based_model, top_n=5
            )
            
            print(f"   📌 Top 5 Recommendations:")
            for i, news_id in enumerate(recs, 1):
                print(f"   {i}. {news_id}")
        except Exception as e:
            print(f"   ⚠️  Error: {e}")
        
        print("\n" + "-" * 60)


# ============================================
# CHƯƠNG TRÌNH CHÍNH
# ============================================

if __name__ == "__main__":
    print("\n🚀 TRAINING COLLABORATIVE FILTERING MODELS\n")
    
    # 1. Load data
    interactions_df = load_interactions_data()
    
    if interactions_df is None:
        exit(1)
    
    # 2. Prepare matrix
    user_item_matrix, user_to_idx, news_to_idx, idx_to_user, idx_to_news = \
        prepare_interaction_matrix(interactions_df)
    
    # 3. Train User-Based CF
    user_based_model = train_user_based_cf(user_item_matrix, n_neighbors=20)
    
    # 4. Train Item-Based CF
    item_based_model, item_user_matrix = train_item_based_cf(user_item_matrix, n_neighbors=20)
    
    # 5. Train Matrix Factorization (optional - takes longer)
    # mf_model = SimpleMatrixFactorization(n_factors=50, n_epochs=10)
    # interactions_list = [
    #     (user_to_idx[u], news_to_idx[n], 1.0)
    #     for u, n in zip(interactions_df[interactions_df['clicked']==1]['user_id'],
    #                     interactions_df[interactions_df['clicked']==1]['news_id'])
    #     if u in user_to_idx and n in news_to_idx
    # ]
    # mf_model.fit(interactions_list, len(user_to_idx), len(news_to_idx))
    
    # 6. Evaluate
    metrics = evaluate_cf_model(
        interactions_df, user_item_matrix, user_to_idx,
        news_to_idx, idx_to_news, user_based_model
    )
    
    # 7. Demo
    demo_cf_recommendations(
        interactions_df, user_item_matrix, user_to_idx,
        news_to_idx, idx_to_user, idx_to_news,
        user_based_model, n_samples=3
    )
    
    # 8. Save models
    save_cf_models(
        user_based_model, item_based_model, item_user_matrix,
        user_to_idx, news_to_idx, idx_to_user, idx_to_news,
        output_dir='data/models'
    )
    
    print("\n" + "=" * 60)
    print("🎉 COLLABORATIVE FILTERING TRAINING COMPLETE!")
    print("=" * 60)
    
    print("\n📊 Summary:")
    print(f"   - Users: {len(user_to_idx):,}")
    print(f"   - News: {len(news_to_idx):,}")
    print(f"   - Interactions: {len(interactions_df):,}")
    print(f"   - Models saved: data/models/")
    
    print("\n🚀 Next Steps:")
    print("   1. Build Hybrid recommendation model")
    print("   2. Integrate into Flask API")
    print("   3. Build frontend interface")