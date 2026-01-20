# """
# MIND Dataset (Microsoft News Dataset) Loader & Processor
# Xử lý dữ liệu từ MIND Small/Large cho News Recommendation System
# """

# import pandas as pd
# import numpy as np
# from pathlib import Path
# import ast

# print("=" * 60)
# print("MIND DATASET LOADER & PROCESSOR")
# print("=" * 60)

# # ============================================
# # PHẦN 1: ĐỌC DỮ LIỆU MIND
# # ============================================

# def load_news_data(news_file_path):
#     """
#     Đọc file news.tsv từ MIND dataset
    
#     Format: NewsID | Category | SubCategory | Title | Abstract | URL | Title_Entities | Abstract_Entities
#     """
#     print(f"\n📰 Đang đọc news data từ: {news_file_path}")
    
#     try:
#         # Đọc file TSV với các cột tương ứng
#         news_df = pd.read_csv(
#             news_file_path,
#             sep='\t',
#             header=None,
#             names=['news_id', 'category', 'subcategory', 'title', 
#                    'abstract', 'url', 'title_entities', 'abstract_entities']
#         )
        
#         print(f"✅ Đã đọc {len(news_df):,} bài báo")
#         print(f"\n📊 Thông tin cột:")
#         print(news_df.info())
        
#         print(f"\n📂 Các category có trong dataset:")
#         print(news_df['category'].value_counts().head(10))
        
#         return news_df
    
#     except Exception as e:
#         print(f"❌ Lỗi khi đọc news data: {e}")
#         return None


# def load_behaviors_data(behaviors_file_path):
#     """
#     Đọc file behaviors.tsv từ MIND dataset
    
#     Format: ImpressionID | UserID | Time | History | Impressions
#     """
#     print(f"\n👥 Đang đọc behaviors data từ: {behaviors_file_path}")
    
#     try:
#         behaviors_df = pd.read_csv(
#             behaviors_file_path,
#             sep='\t',
#             header=None,
#             names=['impression_id', 'user_id', 'time', 'history', 'impressions']
#         )
        
#         print(f"✅ Đã đọc {len(behaviors_df):,} impressions")
#         print(f"👤 Số lượng users: {behaviors_df['user_id'].nunique():,}")
        
#         return behaviors_df
    
#     except Exception as e:
#         print(f"❌ Lỗi khi đọc behaviors data: {e}")
#         return None


# # ============================================
# # PHẦN 2: PHÂN TÍCH DỮ LIỆU
# # ============================================

# def analyze_news_data(news_df):
#     """Phân tích chi tiết news dataset"""
#     print("\n" + "=" * 60)
#     print("📊 PHÂN TÍCH NEWS DATA")
#     print("=" * 60)
    
#     print(f"\n1️⃣ Tổng quan:")
#     print(f"   - Tổng số bài báo: {len(news_df):,}")
#     print(f"   - Số categories: {news_df['category'].nunique()}")
#     print(f"   - Số subcategories: {news_df['subcategory'].nunique()}")
    
#     print(f"\n2️⃣ Top 10 Categories:")
#     print(news_df['category'].value_counts().head(10))
    
#     print(f"\n3️⃣ Thống kê độ dài:")
#     news_df['title_length'] = news_df['title'].str.len()
#     news_df['abstract_length'] = news_df['abstract'].fillna('').str.len()
    
#     print(f"   - Độ dài title trung bình: {news_df['title_length'].mean():.1f} ký tự")
#     print(f"   - Độ dài abstract trung bình: {news_df['abstract_length'].mean():.1f} ký tự")
    
#     print(f"\n4️⃣ Missing values:")
#     print(news_df.isnull().sum())
    
#     print(f"\n5️⃣ Sample 3 bài báo:")
#     print(news_df[['news_id', 'category', 'title']].head(3))


# def analyze_behaviors_data(behaviors_df):
#     """Phân tích chi tiết behaviors dataset"""
#     print("\n" + "=" * 60)
#     print("👥 PHÂN TÍCH BEHAVIORS DATA")
#     print("=" * 60)
    
#     print(f"\n1️⃣ Tổng quan:")
#     print(f"   - Tổng số impressions: {len(behaviors_df):,}")
#     print(f"   - Số lượng users: {behaviors_df['user_id'].nunique():,}")
    
#     # Phân tích history
#     behaviors_df['history_count'] = behaviors_df['history'].fillna('').apply(
#         lambda x: len(x.split()) if x else 0
#     )
    
#     print(f"\n2️⃣ User History:")
#     print(f"   - Trung bình số bài đã đọc: {behaviors_df['history_count'].mean():.1f}")
#     print(f"   - Median số bài đã đọc: {behaviors_df['history_count'].median():.0f}")
#     print(f"   - Max số bài đã đọc: {behaviors_df['history_count'].max()}")
    
#     # Phân tích impressions
#     behaviors_df['impressions_count'] = behaviors_df['impressions'].fillna('').apply(
#         lambda x: len(x.split()) if x else 0
#     )
    
#     print(f"\n3️⃣ Impressions:")
#     print(f"   - Trung bình số bài được show: {behaviors_df['impressions_count'].mean():.1f}")
    
#     print(f"\n4️⃣ Sample 3 dòng:")
#     print(behaviors_df[['user_id', 'history_count', 'impressions_count']].head(3))


# # ============================================
# # PHẦN 3: XỬ LÝ DỮ LIỆU
# # ============================================

# def process_news_data(news_df):
#     """Xử lý và làm sạch news data"""
#     print("\n🔄 Đang xử lý news data...")
    
#     df_processed = news_df.copy()
    
#     # Xử lý missing values
#     df_processed['abstract'].fillna('', inplace=True)
#     df_processed['category'].fillna('Unknown', inplace=True)
#     df_processed['subcategory'].fillna('Unknown', inplace=True)
    
#     # Kết hợp title và abstract
#     #
    

    
#     # Làm sạch text (lowercase, remove extra spaces)
#     df_processed['full_text_cleaned'] = df_processed['full_text'].str.lower().satr.strip()
    
#     print(f"✅ Đã xử lý xong {len(df_processed):,} bài báo")
    
#     return df_processed


# def create_user_item_matrix(behaviors_df, news_df):
#     """
#     Tạo ma trận User-Item từ behaviors data
#     """
#     print("\n📊 Tạo User-Item matrix...")
    
#     # Parse history để lấy danh sách news_id mà user đã click
#     user_news_interactions = []
    
#     for idx, row in behaviors_df.iterrows():
#         user_id = row['user_id']
        
#         # Lấy history (những bài đã đọc)
#         if pd.notna(row['history']) and row['history']:
#             clicked_news = row['history'].split()
#             for news_id in clicked_news:
#                 user_news_interactions.append({
#                     'user_id': user_id,
#                     'news_id': news_id,
#                     'clicked': 1
#                 })
        
#         # Parse impressions (những bài được recommend và có thể đã click)
#         if pd.notna(row['impressions']) and row['impressions']:
#             impressions = row['impressions'].split()
#             for impression in impressions:
#                 parts = impression.split('-')
#                 if len(parts) == 2:
#                     news_id, clicked = parts
#                     user_news_interactions.append({
#                         'user_id': user_id,
#                         'news_id': news_id,
#                         'clicked': int(clicked)
#                     })
    
#     # Tạo DataFrame
#     interactions_df = pd.DataFrame(user_news_interactions)
    
#     print(f"✅ Tạo được {len(interactions_df):,} interactions")
#     print(f"   - Số users: {interactions_df['user_id'].nunique():,}")
#     print(f"   - Số news: {interactions_df['news_id'].nunique():,}")
#     print(f"   - Click rate: {interactions_df['clicked'].mean()*100:.2f}%")
    
#     return interactions_df


# # ============================================
# # PHẦN 4: LƯU DỮ LIỆU ĐÃ XỬ LÝ
# # ============================================

# def save_processed_data(news_df, interactions_df, output_dir='data/processed'):
#     """Lưu dữ liệu đã xử lý"""
#     Path(output_dir).mkdir(parents=True, exist_ok=True)
    
#     print(f"\n💾 Lưu dữ liệu vào {output_dir}...")
    
#     # Lưu news data
#     news_output = f"{output_dir}/mind_news_processed.csv"
#     news_df.to_csv(news_output, index=False, encoding='utf-8')
#     print(f"   ✅ Đã lưu: {news_output}")
    
#     # Lưu interactions data
#     interactions_output = f"{output_dir}/mind_interactions.csv"
#     interactions_df.to_csv(interactions_output, index=False, encoding='utf-8')
#     print(f"   ✅ Đã lưu: {interactions_output}")
    
#     return news_output, interactions_output


# # ============================================
# # CHƯƠNG TRÌNH CHÍNH
# # ============================================

# if __name__ == "__main__":
#     print("\n🚀 MIND DATASET PROCESSOR\n")
    
#     # === CẤU HÌNH ===
#     MIND_TRAIN_DIR = "data/raw/MINDsmall_train"
#     MIND_DEV_DIR = "data/raw/MINDsmall_dev"
    
#     # Process TRAIN data
#     print("📂 Processing TRAIN dataset...")
#     NEWS_FILE = f"{MIND_TRAIN_DIR}/news.tsv"
#     BEHAVIORS_FILE = f"{MIND_TRAIN_DIR}/behaviors.tsv"
    
#     # === THỰC THI ===
    
#     # 1. Đọc dữ liệu
#     news_df = load_news_data(NEWS_FILE)
#     behaviors_df = load_behaviors_data(BEHAVIORS_FILE)
    
#     if news_df is None or behaviors_df is None:
#         print("\n❌ Không thể đọc dữ liệu. Kiểm tra lại đường dẫn!")
#         print(f"\n💡 Đảm bảo file tồn tại:")
#         print(f"   - {NEWS_FILE}")
#         print(f"   - {BEHAVIORS_FILE}")
#     else:
#         # 2. Phân tích dữ liệu
#         analyze_news_data(news_df)
#         analyze_behaviors_data(behaviors_df)
        
#         # 3. Xử lý dữ liệu
#         news_processed = process_news_data(news_df)
#         interactions_df = create_user_item_matrix(behaviors_df, news_df)
        
#         # 4. Lưu kết quả
#         save_processed_data(news_processed, interactions_df)
        
#         print("\n" + "=" * 60)
#         print("🎉 HOÀN THÀNH XỬ LÝ MIND DATASET!")
#         print("=" * 60)
        
#         print(f"\n📊 Tóm tắt:")
#         print(f"   - News articles: {len(news_processed):,}")
#         print(f"   - User interactions: {len(interactions_df):,}")
#         print(f"   - Unique users: {interactions_df['user_id'].nunique():,}")
        
#         print("\n🚀 BƯỚC TIẾP THEO:")
#         print("   1. Xây dựng Content-based Filtering (dựa vào news content)")
#         print("   2. Xây dựng Collaborative Filtering (dựa vào user interactions)")
#         print("   3. Kết hợp Hybrid Recommendation")
#         print("   4. Train models và đánh giá")
#         print("   5. Xây dựng API và Frontend")

import pandas as pd
import ast
import re
import nltk
from nltk.corpus import stopwords

# Download stopwords nếu chưa có
nltk.download("stopwords")
stop_words = set(stopwords.words("english"))

# ============================================================
# 1. Clean text
# ============================================================
def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)  # remove special chars
    words = [w for w in text.split() if w not in stop_words]
    return " ".join(words)

# ============================================================
# 2. Extract entities from MIND dataset
# ============================================================
def extract_entities(entity_str):
    try:
        entities = ast.literal_eval(entity_str)
        if not isinstance(entities, list):
            return ""
        # Trích entity name & type cho embedding mạnh hơn
        return " ".join([f"{e.get('WikidataId', '')} {e.get('Type', '')}" for e in entities])
    except:
        return ""

# ============================================================
# 3. Processing pipeline
# ============================================================
def process_mind_dataset(path_news_tsv):
    print("🔄 Loading MIND dataset...")

    df_raw = pd.read_csv(
        path_news_tsv,
        sep="\t",
        names=[
            "news_id",
            "category",
            "subcategory",
            "title",
            "abstract",
            "url",
            "title_entities",
            "abstract_entities"
        ]
    )

    print(f"📄 Loaded {len(df_raw)} news articles")

    df = df_raw.copy()

    # -------------- Extract Entities -----------------
    print("🔍 Extracting entities...")
    df["title_entities_extracted"] = df["title_entities"].fillna("").apply(extract_entities)
    df["abstract_entities_extracted"] = df["abstract_entities"].fillna("").apply(extract_entities)

    # -------------- Build Weighted Text -----------------
    print("🧱 Building weighted text fields...")

    df["full_text_weighted"] = (
        (df["title"].fillna("") + " ") * 3 +
        (df["abstract"].fillna("") + " ") +
        (df["title_entities_extracted"].fillna("") + " ") * 2 +
        (df["abstract_entities_extracted"].fillna("") + " ") +
        (df["category"].fillna("") + " ") * 2 +
        df["subcategory"].fillna("")
    )

    # -------------- Clean text for embedding -----------------
    print("🧹 Cleaning text for embedding...")

    df["full_text_cleaned"] = df["full_text_weighted"].apply(clean_text)

    print("✅ Processing complete!")
    print(df.head())

    return df

# ============================================================
# 4. Main for standalone running
# ============================================================
if __name__ == "__main__":
    df_processed = process_mind_dataset("data/raw/MINDsmall_train/news.tsv")
    df_processed.to_csv("data/processed/mind_processed.csv", index=False)
    print("💾 Saved to data/processed/mind_processed.csv")
