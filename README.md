# News Recommendation System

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
venv\Scripts\activate     # Windows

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
