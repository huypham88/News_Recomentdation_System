"""
Train Content-Based Recommendation Model
Sử dụng TF-IDF và Cosine Similarity
"""

import pandas as pd
import numpy as np
import pickle
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import re

print("=" * 60)
print("CONTENT-BASED RECOMMENDATION MODEL")
print("=" * 60)

# Download NLTK data
try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt_tab', quiet=True)
except:
    pass

# ============================================
# PHẦN 1: LOAD DỮ LIỆU
# ============================================

def load_processed_news(file_path='data/processed/mind_news_processed.csv'):
    """Load dữ liệu news đã được xử lý"""
    print(f"\n📂 Loading processed news data...")
    
    try:
        df = pd.read_csv(file_path)
        print(f"✅ Loaded {len(df):,} news articles")
        return df
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        print("💡 Run 'python scripts/process_mind_data.py' first!")
        return None


# ============================================
# PHẦN 2: TEXT PREPROCESSING
# ============================================

def preprocess_text(text):
    """Làm sạch và chuẩn hóa text"""
    if not isinstance(text, str) or pd.isna(text):
        return ""
    
    # Lowercase
    text = text.lower()
    
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


def remove_stopwords(text):
    """Loại bỏ stopwords"""
    try:
        stop_words = set(stopwords.words('english'))
        word_tokens = word_tokenize(text)
        filtered_text = [w for w in word_tokens if w not in stop_words]
        return ' '.join(filtered_text)
    except:
        return text


def prepare_text_data(df):
    """Chuẩn bị text data cho TF-IDF"""
    print("\n🔄 Preparing text data...")
    
    df = df.copy()
    
    # Combine title and abstract
    df['full_text'] = df['title'].fillna('') + ' ' + df['abstract'].fillna('')
    
    # Clean text
    print("   - Cleaning text...")
    df['text_cleaned'] = df['full_text'].apply(preprocess_text)
    
    # Remove stopwords
    print("   - Removing stopwords...")
    df['text_processed'] = df['text_cleaned'].apply(remove_stopwords)
    
    # Remove empty texts
    df = df[df['text_processed'].str.len() > 0]
    
    print(f"✅ Prepared {len(df):,} articles")
    
    return df


# ============================================
# PHẦN 3: TF-IDF VECTORIZATION
# ============================================

def create_tfidf_matrix(df, max_features=10000):
    """Tạo TF-IDF matrix"""
    print(f"\n📊 Creating TF-IDF matrix (max_features={max_features})...")
    
    # Initialize TF-IDF Vectorizer
    tfidf = TfidfVectorizer(
        max_features=max_features,
        min_df=2,           # Từ phải xuất hiện ít nhất 2 lần
        max_df=0.8,         # Bỏ từ xuất hiện >80% documents
        ngram_range=(1, 2), # Unigram và bigram
        sublinear_tf=True   # Use log scaling
    )
    
    # Fit and transform
    tfidf_matrix = tfidf.fit_transform(df['text_processed'])
    
    print(f"✅ TF-IDF matrix shape: {tfidf_matrix.shape}")
    print(f"   - Documents: {tfidf_matrix.shape[0]:,}")
    print(f"   - Features: {tfidf_matrix.shape[1]:,}")
    print(f"   - Sparsity: {(1 - tfidf_matrix.nnz / (tfidf_matrix.shape[0] * tfidf_matrix.shape[1])) * 100:.2f}%")
    
    return tfidf_matrix, tfidf


# ============================================
# PHẦN 4: SIMILARITY CALCULATION (ON-DEMAND)
# ============================================

def calculate_similarity_on_demand(news_idx, tfidf_matrix, top_k=100):
    """
    Tính similarity cho 1 news cụ thể (thay vì tính toàn bộ matrix)
    Tiết kiệm RAM rất nhiều!
    
    Args:
        news_idx: Index của news cần tìm similar
        tfidf_matrix: TF-IDF matrix
        top_k: Số lượng news tương tự nhất cần lấy
    """
    # Chỉ tính similarity của 1 dòng
    news_vector = tfidf_matrix[news_idx:news_idx+1]
    similarities = cosine_similarity(news_vector, tfidf_matrix).flatten()
    
    # Lấy top K indices (bỏ chính nó)
    top_indices = similarities.argsort()[-top_k-1:-1][::-1]
    top_scores = similarities[top_indices]
    
    return top_indices, top_scores


# ============================================
# PHẦN 5: RECOMMENDATION FUNCTIONS
# ============================================

def get_recommendations(news_id, df, tfidf_matrix, top_n=10):
    """
    Lấy top N news tương tự với news_id cho trước
    Tính similarity on-demand để tiết kiệm RAM
    
    Args:
        news_id: ID của bài báo
        df: DataFrame chứa news data
        tfidf_matrix: TF-IDF matrix
        top_n: Số lượng recommendations
    
    Returns:
        List of recommended news_ids and scores
    """
    try:
        # Tìm index của news_id
        idx = df[df['news_id'] == news_id].index[0]
        
        # Tính similarity on-demand (chỉ cho news này)
        top_indices, top_scores = calculate_similarity_on_demand(
            idx, tfidf_matrix, top_k=top_n
        )
        
        # Lấy news_ids
        recommended_news = df.iloc[top_indices]['news_id'].tolist()
        scores = top_scores.tolist()
        
        return recommended_news, scores
    
    except IndexError:
        print(f"⚠️  News ID '{news_id}' not found")
        return [], []


def get_recommendations_by_category(category, df, top_n=10):
    """Lấy top N news của một category"""
    category_news = df[df['category'] == category]
    
    if len(category_news) == 0:
        return []
    
    # Random sample hoặc lấy newest
    sampled = category_news.sample(min(top_n, len(category_news)))
    return sampled['news_id'].tolist()


# ============================================
# PHẦN 6: MODEL EVALUATION
# ============================================

def evaluate_content_based_model(df, tfidf_matrix, sample_size=100):
    """Đánh giá model với một số metrics cơ bản"""
    print("\n📈 Evaluating Content-Based Model...")
    
    # Random sample để test
    sample_news = df.sample(min(sample_size, len(df)))
    
    diversity_scores = []
    avg_scores = []
    
    for _, row in sample_news.iterrows():
        news_id = row['news_id']
        category = row['category']
        
        # Get recommendations
        recs, scores = get_recommendations(news_id, df, tfidf_matrix, top_n=10)
        
        if len(recs) > 0:
            # Check diversity - bao nhiêu % khác category
            rec_categories = df[df['news_id'].isin(recs)]['category'].tolist()
            different_category_count = sum([1 for c in rec_categories if c != category])
            diversity = different_category_count / len(rec_categories)
            diversity_scores.append(diversity)
            
            # Average similarity score
            avg_scores.append(np.mean(scores))
    
    print(f"\n✅ Evaluation Results:")
    print(f"   - Sample size: {len(sample_news)}")
    print(f"   - Average diversity: {np.mean(diversity_scores):.2%}")
    print(f"   - Diversity std: {np.std(diversity_scores):.2%}")
    print(f"   - Average similarity: {np.mean(avg_scores):.4f}")
    
    return {
        'diversity_mean': np.mean(diversity_scores),
        'diversity_std': np.std(diversity_scores),
        'avg_similarity': np.mean(avg_scores)
    }


# ============================================
# PHẦN 7: SAVE MODEL
# ============================================

def save_model(df, tfidf, output_dir='data/models'):
    """
    Lưu model và data cần thiết
    KHÔNG lưu similarity matrix (quá lớn, tính on-demand)
    """
    print(f"\n💾 Saving model to {output_dir}...")
    
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Save TF-IDF vectorizer
    tfidf_path = f"{output_dir}/tfidf_vectorizer.pkl"
    with open(tfidf_path, 'wb') as f:
        pickle.dump(tfidf, f)
    print(f"   ✅ Saved: {tfidf_path}")
    
    # Save TF-IDF matrix (sparse, nhẹ hơn nhiều)
    tfidf_matrix_path = f"{output_dir}/tfidf_matrix.npz"
    from scipy.sparse import save_npz
    # Get the matrix from the saved vectorizer
    # We'll need to transform the data again or pass it as parameter
    print(f"   ⚠️  TF-IDF matrix will be computed on-demand")
    
    # Save news mapping (news_id to index)
    news_mapping_path = f"{output_dir}/news_id_mapping.pkl"
    news_mapping = {news_id: idx for idx, news_id in enumerate(df['news_id'])}
    with open(news_mapping_path, 'wb') as f:
        pickle.dump(news_mapping, f)
    print(f"   ✅ Saved: {news_mapping_path}")
    
    # Save processed news data (lightweight version)
    news_data_path = f"{output_dir}/news_data.pkl"
    news_data = df[['news_id', 'category', 'subcategory', 'title', 'text_processed']].to_dict('records')
    with open(news_data_path, 'wb') as f:
        pickle.dump(news_data, f)
    print(f"   ✅ Saved: {news_data_path}")
    
    print("\n✅ Model saved successfully!")
    print("💡 Similarity will be calculated on-demand to save memory")


# ============================================
# PHẦN 8: DEMO RECOMMENDATIONS
# ============================================

def demo_recommendations(df, tfidf_matrix, n_samples=3):
    """Demo recommendations cho một vài bài báo"""
    print("\n" + "=" * 60)
    print("🎯 DEMO RECOMMENDATIONS")
    print("=" * 60)
    
    # Random sample
    sample_news = df.sample(n_samples)
    
    for idx, row in sample_news.iterrows():
        news_id = row['news_id']
        title = row['title']
        category = row['category']
        
        print(f"\n📰 Original News:")
        print(f"   ID: {news_id}")
        print(f"   Title: {title}")
        print(f"   Category: {category}")
        
        # Get recommendations
        recs, scores = get_recommendations(news_id, df, tfidf_matrix, top_n=5)
        
        print(f"\n   📌 Top 5 Recommendations:")
        for i, (rec_id, score) in enumerate(zip(recs, scores), 1):
            rec_row = df[df['news_id'] == rec_id].iloc[0]
            print(f"   {i}. [{rec_row['category']}] {rec_row['title'][:60]}...")
            print(f"      Similarity: {score:.4f}")
        
        print("\n" + "-" * 60)


# ============================================
# CHƯƠNG TRÌNH CHÍNH
# ============================================

if __name__ == "__main__":
    print("\n🚀 TRAINING CONTENT-BASED MODEL\n")
    
    # 1. Load data
    df = load_processed_news()
    
    if df is None:
        exit(1)
    
    # 2. Prepare text
    df = prepare_text_data(df)
    
    # 3. Create TF-IDF matrix
    tfidf_matrix, tfidf_vectorizer = create_tfidf_matrix(df, max_features=10000)
    
    print("\n💡 Using on-demand similarity calculation (memory-efficient)")
    
    # 4. Evaluate (without pre-computing full similarity matrix)
    metrics = evaluate_content_based_model(df, tfidf_matrix, sample_size=100)
    
    # 5. Demo
    demo_recommendations(df, tfidf_matrix, n_samples=3)
    
    # 6. Save model (without similarity matrix to save space)
    # Also save the TF-IDF matrix for on-demand similarity calculation
    save_model(df, tfidf_vectorizer)
    
    # Save TF-IDF matrix separately (sparse format, much smaller)
    from scipy.sparse import save_npz
    tfidf_matrix_path = "data/models/tfidf_matrix.npz"
    save_npz(tfidf_matrix_path, tfidf_matrix)
    print(f"\n   ✅ Saved TF-IDF matrix: {tfidf_matrix_path}")
    
    print("\n" + "=" * 60)
    print("🎉 CONTENT-BASED MODEL TRAINING COMPLETE!")
    print("=" * 60)
    
    print("\n📊 Summary:")
    print(f"   - Total news: {len(df):,}")
    print(f"   - TF-IDF features: {tfidf_matrix.shape[1]:,}")
    print(f"   - Model saved: data/models/")
    print(f"   - Memory-efficient: Similarity computed on-demand ✅")
    
    print("\n🚀 Next Steps:")
    print("   1. Train Collaborative Filtering model")
    print("   2. Build Hybrid model")
    print("   3. Integrate into API")