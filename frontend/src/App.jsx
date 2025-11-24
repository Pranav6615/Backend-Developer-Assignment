import { useState } from 'react';
import Auth from './Auth';
import TaskManager from './TaskManager'; // <-- Import this

function App() {
  const [token, setToken] = useState(localStorage.getItem('token'));

  const handleLogout = () => {
    localStorage.removeItem('token');
    setToken(null);
  };

  return (
    <div className="App" style={{ fontFamily: 'Arial, sans-serif' }}>
      {!token ? (
        <Auth onLogin={(newToken) => setToken(newToken)} />
      ) : (
        <div style={{ padding: '20px', maxWidth: '600px', margin: '0 auto' }}>
          
          {/* Header Section */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <h1>Dashboard</h1>
            <button onClick={handleLogout} style={{ padding: '8px 15px', background: '#333', color: 'white', border: 'none', cursor: 'pointer' }}>
              Logout
            </button>
          </div>
          
          <p>Welcome! You are securely logged in.</p>

          {/* Render the Task Manager Component */}
          <TaskManager />

        </div>
      )}
    </div>
  );
}

export default App;