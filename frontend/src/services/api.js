// frontend/src/services/api.js
// API service để gọi backend

import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// ==========================================
// NEWS APIs
// ==========================================

export const getNews = async (page = 1, perPage = 20, category = null) => {
  try {
    const params = { page, per_page: perPage };
    if (category) params.category = category;
    
    const response = await api.get('/news', { params });
    return response.data;
  } catch (error) {
    console.error('Error fetching news:', error);
    throw error;
  }
};

export const getNewsDetail = async (newsId) => {
  try {
    const response = await api.get(`/news/${newsId}`);
    return response.data;
  } catch (error) {
    console.error('Error fetching news detail:', error);
    throw error;
  }
};

// ==========================================
// RECOMMENDATIONS APIs
// ==========================================

export const getContentRecommendations = async (newsId, topN = 10) => {
  try {
    const response = await api.get(`/recommendations/content/${newsId}`, {
      params: { top_n: topN }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching content recommendations:', error);
    throw error;
  }
};

export const getCollaborativeRecommendations = async (userId, topN = 10) => {
  try {
    const response = await api.get(`/recommendations/collaborative/${userId}`, {
      params: { top_n: topN }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching collaborative recommendations:', error);
    throw error;
  }
};

export const getHybridRecommendations = async (userId, history = [], topN = 10) => {
  try {
    const response = await api.post('/recommendations/hybrid', {
      user_id: userId,
      history,
      top_n: topN
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching hybrid recommendations:', error);
    throw error;
  }
};

// ==========================================
// OTHER APIs
// ==========================================

export const getTrending = async (topN = 10) => {
  try {
    const response = await api.get('/trending', {
      params: { top_n: topN }
    });
    return response.data;
  } catch (error) {
    console.error('Error fetching trending:', error);
    throw error;
  }
};

export const getCategories = async () => {
  try {
    const response = await api.get('/categories');
    return response.data;
  } catch (error) {
    console.error('Error fetching categories:', error);
    throw error;
  }
};

export const searchNews = async (query, topN = 20) => {
  try {
    const response = await api.get('/search', {
      params: { q: query, top_n: topN }
    });
    return response.data;
  } catch (error) {
    console.error('Error searching news:', error);
    throw error;
  }
};

export const recordClick = async (userId, newsId) => {
  try {
    const response = await api.post('/click', {
      user_id: userId,
      news_id: newsId,
      timestamp: new Date().toISOString()
    });
    return response.data;
  } catch (error) {
    console.error('Error recording click:', error);
    throw error;
  }
};

export default api;