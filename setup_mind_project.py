"""
Setup Project Structure for News Recommendation System with MIND Dataset
Tự động tạo toàn bộ cấu trúc thư mục và files cần thiết
"""

import os
from pathlib import Path

def create_directory_structure():
    """Tạo cấu trúc thư mục"""
    
    print("\n🚀 BẮT ĐẦU TẠO CẤU TRÚC DỰ ÁN...")
    print("=" * 60)
    
    directories = [
        # Data directories
        "data/raw/MINDsmall_train",
        "data/raw/MINDsmall_dev",
        "data/processed",
        "data/models",
        "data/embeddings",
        
        # Backend directories
        "backend/models",
        "backend/services",
        "backend/routes",
        "backend/utils",
        "backend/config",
        
        # Frontend directories
        "frontend/public",
        "frontend/src/components",
        "frontend/src/pages",
        "frontend/src/services",
        "frontend/src/assets",
        "frontend/src/utils",
        
        # Other directories
        "notebooks",
        "scripts",
        "tests",
        "docs",
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created: {directory}/")
    
    print("\n" + "=" * 60)


def create_python_init_files():
    """Tạo __init__.py files"""
    
    print("\n🐍 Tạo Python package files...")
    print("=" * 60)
    
    init_files = [
        "backend/__init__.py",
        "backend/models/__init__.py",
        "backend/services/__init__.py",
        "backend/routes/__init__.py",
        "backend/utils/__init__.py",
        "backend/config/__init__.py",
    ]
    
    for init_file in init_files:
        Path(init_file).touch()
        print(f"✅ Created: {init_file}")
    
    print("=" * 60)


def create_backend_requirements():
    """Tạo requirements.txt"""
    
    print("\n📦 Tạo requirements.txt...")
    
    requirements = """# Web Framework
flask==3.1.0
flask-cors==5.0.0
flask-sqlalchemy==3.1.1

# Data Processing
pandas==2.2.3
numpy==2.1.3

# Machine Learning
scikit-learn==1.5.2
scipy==1.13.1

# NLP
nltk==3.9.1

# Database
sqlalchemy==2.0.36

# Utilities
python-dotenv==1.0.1
requests==2.32.3

# Evaluation
matplotlib==3.9.2
seaborn==0.13.2

# Optional: Deep Learning (uncomment if needed)
# torch==2.5.1
# transformers==4.46.3
"""
    
    with open("backend/requirements.txt", "w", encoding="utf-8") as f:
        f.write(requirements)
    
    print("✅ Created: backend/requirements.txt")


def create_env_file():
    """Tạo .env file"""
    
    print("\n🔐 Tạo .env file...")
    
    env_content = """# Database
DATABASE_URL=sqlite:///news_recommendation.db

# API Settings
API_PORT=5000
DEBUG=True
SECRET_KEY=your-secret-key-change-this

# MIND Dataset Paths
MIND_TRAIN_DIR=data/raw/MINDsmall_train
MIND_DEV_DIR=data/raw/MINDsmall_dev
PROCESSED_DATA_DIR=data/processed
MODELS_DIR=data/models

# Model Settings
CONTENT_MODEL_PATH=data/models/content_based_model.pkl
COLLAB_MODEL_PATH=data/models/collaborative_model.pkl
TFIDF_VECTORIZER_PATH=data/models/tfidf_vectorizer.pkl

# Recommendation Settings
NUM_RECOMMENDATIONS=10
MIN_USER_HISTORY=3

# Frontend
FRONTEND_URL=http://localhost:5173
"""
    
    with open(".env", "w", encoding="utf-8") as f:
        f.write(env_content)
    
    print("✅ Created: .env")


def create_gitignore():
    """Tạo .gitignore"""
    
    print("\n🚫 Tạo .gitignore...")
    
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
.venv/

# Data
data/raw/
data/processed/*.csv
data/processed/*.npy
data/models/*.pkl
data/embeddings/

# IDE
.vscode/
.idea/
*.swp
.cursor/

# Environment
.env
.env.local

# Node
node_modules/
dist/
.cache/

# OS
.DS_Store
Thumbs.db

# Database
*.db
*.sqlite
*.sqlite3

# Jupyter
.ipynb_checkpoints/
*.ipynb

# Logs
*.log
logs/

# Model outputs
outputs/
checkpoints/
"""
    
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    
    print("✅ Created: .gitignore")


def create_config_file():
    """Tạo config.py"""
    
    print("\n⚙️ Tạo backend/config/config.py...")
    
    config_content = '''"""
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
'''
    
    with open("backend/config/config.py", "w", encoding="utf-8") as f:
        f.write(config_content)
    
    print("✅ Created: backend/config/config.py")


def create_main_app():
    """Tạo Flask app chính"""
    
    print("\n🌐 Tạo backend/app.py...")
    
    app_content = '''"""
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
            'recommendations': '/api/recommendations/:userId',
            'trending': '/api/trending',
            'categories': '/api/categories',
            'search': '/api/search'
        }
    })

# Import routes (will be created later)
# from backend.routes import news_routes, recommendation_routes
# app.register_blueprint(news_routes.bp)
# app.register_blueprint(recommendation_routes.bp)

if __name__ == '__main__':
    print("🚀 Starting News Recommendation API...")
    print(f"📡 Server running on http://localhost:{app.config['API_PORT']}")
    print(f"🔧 Debug mode: {app.config['DEBUG']}")
    
    app.run(
        host='0.0.0.0',
        port=app.config['API_PORT'],
        debug=app.config['DEBUG']
    )
'''
    
    with open("backend/app.py", "w", encoding="utf-8") as f:
        f.write(app_content)
    
    print("✅ Created: backend/app.py")


def create_readme():
    """Tạo README.md"""
    
    print("\n📖 Tạo README.md...")
    
    readme_content = """# News Recommendation System

Hệ thống gợi ý tin tức sử dụng **MIND (Microsoft News Dataset)** với Machine Learning.

## 🎯 Features

- **Personalized Recommendations**: Gợi ý tin tức cá nhân hóa dựa trên lịch sử đọc
- **Content-Based Filtering**: Gợi ý tin tức tương tự dựa trên nội dung
- **Collaborative Filtering**: Gợi ý dựa trên hành vi người dùng tương tự
- **Hybrid Approach**: Kết hợp cả hai phương pháp
- **Trending News**: Tin tức phổ biến và hot nhất
- **Category Browsing**: Duyệt tin theo danh mục
- **Search**: Tìm kiếm tin tức

## 🛠️ Tech Stack

**Backend:**
- Python 3.13
- Flask
- Scikit-learn
- Pandas, NumPy
- SQLAlchemy

**Frontend:**
- React + Vite
- Tailwind CSS
- Axios

**Dataset:**
- MIND (Microsoft News Dataset)
- ~160K news articles
- ~50K users
- Real user interactions

## 📦 Installation

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd CDIO4
```

### 2. Setup Backend
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\\Scripts\\activate     # Windows

# Install dependencies
cd backend
pip install -r requirements.txt
```

### 3. Download MIND Dataset
Download from: https://msnews.github.io/

Extract to:
```
data/raw/MINDsmall_train/
├── news.tsv
└── behaviors.tsv

data/raw/MINDsmall_dev/
├── news.tsv
└── behaviors.tsv
```

### 4. Process Data
```bash
python scripts/process_mind_data.py
```

### 5. Train Models
```bash
python scripts/train_models.py
```

### 6. Run Backend
```bash
cd backend
python app.py
```

Backend sẽ chạy tại: http://localhost:5000

### 7. Setup Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend sẽ chạy tại: http://localhost:5173

## 📊 Project Structure

```
CDIO4/
├── data/
│   ├── raw/                    # MIND dataset
│   ├── processed/              # Processed data
│   └── models/                 # Trained models
├── backend/
│   ├── models/                 # Database models
│   ├── services/               # Business logic
│   ├── routes/                 # API routes
│   ├── utils/                  # Utilities
│   ├── config/                 # Configuration
│   ├── app.py                  # Main Flask app
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
├── notebooks/                  # Jupyter notebooks
├── scripts/                    # Processing scripts
├── tests/                      # Unit tests
├── .env                        # Environment variables
├── .gitignore
└── README.md
```

## 🚀 API Endpoints

### News
- `GET /api/news` - Get all news
- `GET /api/news/:id` - Get news detail
- `GET /api/categories` - Get all categories
- `GET /api/search?q=keyword` - Search news

### Recommendations
- `GET /api/recommendations/:userId` - Get personalized recommendations
- `GET /api/trending` - Get trending news
- `GET /api/similar/:newsId` - Get similar news

### User Interactions
- `POST /api/click` - Record user click
- `GET /api/history/:userId` - Get user history

## 📈 Model Evaluation

### Metrics:
- **Precision@K**: Tỷ lệ tin tức relevant trong top K
- **Recall@K**: Tỷ lệ tin relevant được tìm thấy
- **NDCG@K**: Normalized Discounted Cumulative Gain
- **MRR**: Mean Reciprocal Rank
- **AUC**: Area Under ROC Curve

## 📝 Development

### Process Data
```bash
python scripts/process_mind_data.py
```

### Train Models
```bash
# Content-Based Model
python scripts/train_content_based.py

# Collaborative Filtering
python scripts/train_collaborative.py

# Hybrid Model
python scripts/train_hybrid.py
```

### Run Tests
```bash
pytest tests/
```

## 📚 References

- [MIND Dataset](https://msnews.github.io/)
- [Recommendation Systems](https://developers.google.com/machine-learning/recommendation)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)

## 👨‍💻 Author

**CDIO4 Project** - News Recommendation System  
Year: 2024-2025

## 📄 License

MIT License
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print("✅ Created: README.md")


def create_download_script():
    """Tạo script download MIND dataset"""
    
    print("\n📥 Tạo scripts/download_mind_dataset.py...")
    
    download_script = '''"""
Script to download MIND dataset
"""

import os
import urllib.request
import zipfile
from pathlib import Path

def download_mind_dataset():
    """Download MIND Small dataset"""
    
    print("📥 DOWNLOADING MIND DATASET...")
    print("=" * 60)
    
    # URLs
    MIND_SMALL_TRAIN_URL = "https://mind201910small.blob.core.windows.net/release/MINDsmall_train.zip"
    MIND_SMALL_DEV_URL = "https://mind201910small.blob.core.windows.net/release/MINDsmall_dev.zip"
    
    # Directories
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    # Download Train
    print("\\n1️⃣ Downloading MINDsmall_train.zip...")
    train_zip = raw_dir / "MINDsmall_train.zip"
    
    if not train_zip.exists():
        urllib.request.urlretrieve(MIND_SMALL_TRAIN_URL, train_zip)
        print("✅ Downloaded MINDsmall_train.zip")
    else:
        print("⏭️  MINDsmall_train.zip already exists")
    
    # Download Dev
    print("\\n2️⃣ Downloading MINDsmall_dev.zip...")
    dev_zip = raw_dir / "MINDsmall_dev.zip"
    
    if not dev_zip.exists():
        urllib.request.urlretrieve(MIND_SMALL_DEV_URL, dev_zip)
        print("✅ Downloaded MINDsmall_dev.zip")
    else:
        print("⏭️  MINDsmall_dev.zip already exists")
    
    # Extract Train
    print("\\n3️⃣ Extracting MINDsmall_train.zip...")
    with zipfile.ZipFile(train_zip, 'r') as zip_ref:
        zip_ref.extractall(raw_dir / "MINDsmall_train")
    print("✅ Extracted to data/raw/MINDsmall_train/")
    
    # Extract Dev
    print("\\n4️⃣ Extracting MINDsmall_dev.zip...")
    with zipfile.ZipFile(dev_zip, 'r') as zip_ref:
        zip_ref.extractall(raw_dir / "MINDsmall_dev")
    print("✅ Extracted to data/raw/MINDsmall_dev/")
    
    print("\\n" + "=" * 60)
    print("🎉 DOWNLOAD COMPLETE!")
    print("=" * 60)
    print("\\n📂 Dataset location:")
    print("   - Train: data/raw/MINDsmall_train/")
    print("   - Dev: data/raw/MINDsmall_dev/")

if __name__ == "__main__":
    download_mind_dataset()
'''
    
    Path("scripts").mkdir(exist_ok=True)
    with open("scripts/download_mind_dataset.py", "w", encoding="utf-8") as f:
        f.write(download_script)
    
    print("✅ Created: scripts/download_mind_dataset.py")


def print_next_steps():
    """In hướng dẫn các bước tiếp theo"""
    
    print("\n" + "=" * 60)
    print("🎉 HOÀN THÀNH TẠO CẤU TRÚC DỰ ÁN!")
    print("=" * 60)
    
    print("\n📋 CẤU TRÚC DỰ ÁN ĐÃ TẠO:\n")
    print("""
CDIO4/
├── data/
│   ├── raw/MINDsmall_train/     # Đặt MIND train data ở đây
│   ├── raw/MINDsmall_dev/       # Đặt MIND dev data ở đây
│   ├── processed/               # Dữ liệu đã xử lý
│   └── models/                  # Trained models
├── backend/
│   ├── models/                  # Database models
│   ├── services/                # Business logic
│   ├── routes/                  # API endpoints
│   ├── utils/                   # Utilities
│   ├── config/                  # Configuration
│   │   └── config.py           ✅ Đã tạo
│   ├── app.py                  ✅ Đã tạo
│   └── requirements.txt        ✅ Đã tạo
├── frontend/                    # React app (sẽ setup sau)
├── notebooks/                   # Jupyter notebooks
├── scripts/
│   └── download_mind_dataset.py ✅ Đã tạo
├── tests/                       # Unit tests
├── .env                        ✅ Đã tạo
├── .gitignore                  ✅ Đã tạo
└── README.md                   ✅ Đã tạo
    """)
    
    print("\n🚀 CÁC BƯỚC TIẾP THEO:\n")
    print("1️⃣ Download MIND Dataset:")
    print("   python scripts/download_mind_dataset.py")
    print("   Hoặc tải thủ công từ: https://msnews.github.io/")
    
    print("\n2️⃣ Cài đặt dependencies:")
    print("   cd backend")
    print("   python -m pip install --upgrade pip")
    print("   pip install -r requirements.txt")
    
    print("\n3️⃣ Test Flask app:")
    print("   python backend/app.py")
    print("   Mở browser: http://localhost:5000")
    
    print("\n4️⃣ Xử lý MIND dataset:")
    print("   python scripts/process_mind_data.py")
    
    print("\n5️⃣ Train models:")
    print("   python scripts/train_content_based.py")
    print("   python scripts/train_collaborative.py")
    
    print("\n6️⃣ Build Frontend:")
    print("   cd frontend")
    print("   npm create vite@latest . -- --template react")
    print("   npm install")
    
    print("\n" + "=" * 60)
    print("💡 TIP: Mở project trong Cursor IDE để code nhanh hơn!")
    print("=" * 60)


def main():
    """Main function"""
    print("\n")
    print("█" * 60)
    print("█" + " " * 58 + "█")
    print("█" + " " * 8 + "NEWS RECOMMENDATION SYSTEM - MIND DATASET" + " " * 9 + "█")
    print("█" + " " * 18 + "Project Setup Script" + " " * 21 + "█")
    print("█" + " " * 58 + "█")
    print("█" * 60)
    
    # Create structure
    create_directory_structure()
    create_python_init_files()
    create_backend_requirements()
    create_env_file()
    create_gitignore()
    create_config_file()
    create_main_app()
    create_readme()
    create_download_script()
    
    # Print instructions
    print_next_steps()
    
    print("\n✨ Setup hoàn tất! Chúc bạn code vui vẻ! ✨\n")


if __name__ == "__main__":
    main()