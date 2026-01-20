import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home.jsx';
import { NewsDetail} from './pages/NewsDetails.jsx';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/news/:newsId" element={<NewsDetail />} />
      </Routes>
    </Router>
  );
}

export default App;