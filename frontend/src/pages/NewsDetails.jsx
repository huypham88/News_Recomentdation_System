import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import {
  getNewsDetail,
  getContentRecommendations,
  recordClick
} from '../services/api';
import { RecommendedSection } from '../components/NewsCard.jsx';

export const NewsDetail = () => {
  const { newsId } = useParams();
  const navigate = useNavigate();
  
  const [news, setNews] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [recsLoading, setRecsLoading] = useState(true);

  useEffect(() => {
    if (newsId) {
      fetchNewsDetail();
      fetchRecommendations();
    }
  }, [newsId]);

  const fetchNewsDetail = async () => {
    setLoading(true);
    try {
      const response = await getNewsDetail(newsId);
      if (response.success) {
        setNews(response.data);
        
        // Record view
        try {
          await recordClick('demo_user', newsId);
        } catch (error) {
          // Ignore
        }
      }
    } catch (error) {
      console.error('Error fetching news detail:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchRecommendations = async () => {
    setRecsLoading(true);
    try {
      const response = await getContentRecommendations(newsId, 8);
      if (response.success) {
        setRecommendations(response.recommendations);
      }
    } catch (error) {
      console.error('Error fetching recommendations:', error);
    } finally {
      setRecsLoading(false);
    }
  };

  const handleRecommendationClick = (recNewsId) => {
    navigate(`/news/${recNewsId}`);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  if (!news) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">News not found</h2>
          <Link to="/" className="text-blue-600 hover:underline">
            Back to home
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <Link to="/" className="text-blue-600 hover:underline">
            ← Back to Home
          </Link>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 py-8">
        {/* News Content */}
        <article className="bg-white rounded-lg shadow-md p-8 mb-8">
          {/* Category Badge */}
          <div className="flex items-center gap-2 mb-4">
            <span className="inline-block bg-blue-100 text-blue-800 text-sm font-semibold px-3 py-1 rounded">
              {news.category}
            </span>
            {news.subcategory && (
              <span className="text-sm text-gray-600">
                {news.subcategory}
              </span>
            )}
          </div>

          {/* Title */}
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            {news.title}
          </h1>

          {/* Meta */}
          <div className="text-gray-500 text-sm mb-6">
            News ID: {news.news_id}
          </div>

          {/* Content Placeholder */}
          <div className="prose max-w-none text-gray-700">
            <p className="text-lg leading-relaxed">
              This is a demo news recommendation system. 
              The actual content is not displayed, but the recommendation engine 
              is analyzing this article to suggest similar news based on content similarity.
            </p>
          </div>
        </article>

        {/* Recommendations */}
        <RecommendedSection
          title="📌 You May Also Like"
          recommendations={recommendations}
          loading={recsLoading}
          onNewsClick={handleRecommendationClick}
        />
      </main>
    </div>
  );
};