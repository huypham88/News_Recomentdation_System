// frontend/src/pages/Home.jsx
// Home page với news list và recommendations

import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  getNews, 
  getTrending, 
  getCategories,
  searchNews,
  recordClick 
} from '../services/api';
import NewsCard from '../components/NewsCard.jsx';
import { 
  NewsList, 
  CategoryFilter, 
  SearchBar, 
  RecommendedSection,
  Pagination 
} from '../components/NewsCard.jsx';

const Home = () => {
  const navigate = useNavigate();
  
  // State
  const [news, setNews] = useState([]);
  const [trending, setTrending] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [trendingLoading, setTrendingLoading] = useState(true);
  
  // Filters & Pagination
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const perPage = 12;

  // Fetch news
  useEffect(() => {
    fetchNews();
  }, [currentPage, selectedCategory]);

  // Fetch trending & categories on mount
  useEffect(() => {
    fetchTrending();
    fetchCategories();
  }, []);

  const fetchNews = async () => {
    setLoading(true);
    try {
      const response = await getNews(currentPage, perPage, selectedCategory);
      if (response.success) {
        setNews(response.data);
        setTotalPages(response.pagination.total_pages);
      }
    } catch (error) {
      console.error('Error fetching news:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchTrending = async () => {
    setTrendingLoading(true);
    try {
      const response = await getTrending(8);
      if (response.success) {
        setTrending(response.trending);
      }
    } catch (error) {
      console.error('Error fetching trending:', error);
    } finally {
      setTrendingLoading(false);
    }
  };

  const fetchCategories = async () => {
    try {
      const response = await getCategories();
      if (response.success) {
        setCategories(response.categories);
      }
    } catch (error) {
      console.error('Error fetching categories:', error);
    }
  };

  const handleSearch = async (query) => {
    setSearchQuery(query);
    setLoading(true);
    try {
      const response = await searchNews(query, 20);
      if (response.success) {
        setNews(response.results);
        setTotalPages(1); // Search doesn't have pagination
      }
    } catch (error) {
      console.error('Error searching:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCategoryChange = (category) => {
    setSelectedCategory(category);
    setCurrentPage(1);
    setSearchQuery('');
  };

  const handleNewsClick = async (newsId) => {
    // Record click (optional)
    try {
      await recordClick('demo_user', newsId);
    } catch (error) {
      // Ignore click recording errors
    }
    
    // Navigate to detail page
    navigate(`/news/${newsId}`);
  };

  const handlePageChange = (page) => {
    setCurrentPage(page);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">
            📰 News Recommendation System
          </h1>
          <p className="text-gray-600 mt-1">
            Powered by MIND Dataset & Machine Learning
          </p>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Search Bar */}
        <SearchBar onSearch={handleSearch} />

        {/* Trending Section */}
        <RecommendedSection
          title="🔥 Trending News"
          recommendations={trending}
          loading={trendingLoading}
          onNewsClick={handleNewsClick}
        />

        {/* Category Filter */}
        <CategoryFilter
          categories={categories}
          selectedCategory={selectedCategory}
          onCategoryChange={handleCategoryChange}
        />

        {/* Search/Filter Info */}
        {searchQuery && (
          <div className="mb-4">
            <span className="text-gray-600">
              Search results for: <strong>{searchQuery}</strong>
            </span>
            <button
              onClick={() => {
                setSearchQuery('');
                setCurrentPage(1);
                fetchNews();
              }}
              className="ml-4 text-blue-600 hover:underline"
            >
              Clear search
            </button>
          </div>
        )}

        {selectedCategory && (
          <div className="mb-4">
            <span className="text-gray-600">
              Category: <strong>{selectedCategory}</strong>
            </span>
            <button
              onClick={() => handleCategoryChange(null)}
              className="ml-4 text-blue-600 hover:underline"
            >
              Show all
            </button>
          </div>
        )}

        {/* News List */}
        <NewsList
          news={news}
          loading={loading}
          onNewsClick={handleNewsClick}
        />

        {/* Pagination */}
        {!loading && !searchQuery && totalPages > 1 && (
          <Pagination
            currentPage={currentPage}
            totalPages={totalPages}
            onPageChange={handlePageChange}
          />
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white mt-12 py-6 border-t">
        <div className="max-w-7xl mx-auto px-4 text-center text-gray-600">
          <p>News Recommendation System - CDIO4 Project</p>
          <p className="text-sm mt-1">Using MIND Dataset (Microsoft News)</p>
        </div>
      </footer>
    </div>
  );
};

export default Home