import axios from 'axios';

const API_URL = '/api/auth'; // Using relative URL to leverage Vite's proxy

const login = async (username, password) => {
  const params = new URLSearchParams();
  params.append('username', username);
  params.append('password', password);

  const response = await axios.post(`${API_URL}/login`, params, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
  });
  return response.data;
};

const logout = async () => {
  const response = await axios.post(`${API_URL}/logout`);
  return response.data;
};

const getStatus = async () => {
  try {
    const response = await axios.get(`${API_URL}/status`);
    return response.data;
  } catch (error) {
    if (error.response && error.response.status === 401) {
      return null; // Not authenticated
    }
    throw error; // Other errors
  }
};

const authService = {
  login,
  logout,
  getStatus,
};

export default authService;
