import React, { useState, useEffect } from 'react';
import LoginPage from './pages/LoginPage';
import AnnotatorPage from './pages/AnnotatorPage';
import authService from './services/auth';
import './App.css';

function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const checkAuthStatus = async () => {
      setLoading(true);
      try {
        const currentUser = await authService.getStatus();
        setUser(currentUser);
      } catch (error) {
        setUser(null);
      } finally {
        setLoading(false);
      }
    };

    checkAuthStatus();
  }, []);

  const handleLoginSuccess = () => {
    // Refetch user status to update the app state
    const checkAuthStatus = async () => {
      const currentUser = await authService.getStatus();
      setUser(currentUser);
    };
    checkAuthStatus();
  };

  const handleLogout = async () => {
    await authService.logout();
    setUser(null);
  };

  if (loading) {
    return <div>Loading...</div>;
  }

  return (
    <div className="App">
      {user ? (
        <AnnotatorPage user={user} onLogout={handleLogout} />
      ) : (
        <LoginPage onLoginSuccess={handleLoginSuccess} />
      )}
    </div>
  );
}

export default App;


