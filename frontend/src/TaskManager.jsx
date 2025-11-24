import React, { useState, useEffect } from 'react';
import axios from 'axios';

export default function TaskManager() {
  const [tasks, setTasks] = useState([]);
  const [newTask, setNewTask] = useState('');
  const [message, setMessage] = useState('');
  const [userRole, setUserRole] = useState('user'); // Store the role

  const token = localStorage.getItem('token');
  const config = {
    headers: { Authorization: `Bearer ${token}` }
  };

  const baseURL = 'http://127.0.0.1:5000';

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      const res = await axios.get(`${baseURL}/api/v1/tasks/`, config);
      setTasks(res.data.tasks);
      // The backend now sends the role back in the response
      if (res.data.role) {
        setUserRole(res.data.role);
      }
    } catch (err) {
      console.error('Error fetching tasks', err);
      setMessage('Could not load tasks.');
    }
  };

  const addTask = async (e) => {
    e.preventDefault();
    if (!newTask) return;

    try {
      await axios.post(`${baseURL}/api/v1/tasks/`, { title: newTask }, config);
      setNewTask('');
      setMessage('Task added!');
      fetchTasks(); 
      setTimeout(() => setMessage(''), 3000);
    } catch (err) {
      setMessage('Error adding task');
    }
  };

  const deleteTask = async (id) => {
    if (!window.confirm('Are you sure?')) return;
    
    try {
      await axios.delete(`${baseURL}/api/v1/tasks/${id}`, config);
      setMessage('Task deleted');
      fetchTasks();
      setTimeout(() => setMessage(''), 3000);
    } catch (err) {
      // If a standard user tries to delete someone else's task (via API tools), this catches it
      if (err.response && err.response.status === 403) {
        setMessage('Permission Denied: You cannot delete this task.');
      } else {
        setMessage('Error deleting task');
      }
    }
  };

  return (
    <div style={{ marginTop: '20px', borderTop: '1px solid #eee', paddingTop: '20px' }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <h3>{userRole === 'admin' ? 'All Tasks (Admin Mode)' : 'My Tasks'}</h3>
        {userRole === 'admin' && (
          <span style={{ background: 'red', color: 'white', padding: '2px 8px', borderRadius: '4px', fontSize: '12px' }}>
            ADMIN
          </span>
        )}
      </div>
      
      {message && <p style={{ color: 'blue' }}>{message}</p>}

      <form onSubmit={addTask} style={{ marginBottom: '20px' }}>
        <input 
          type="text" 
          placeholder="New Task..." 
          value={newTask} 
          onChange={(e) => setNewTask(e.target.value)} 
          style={{ padding: '8px', width: '200px', marginRight: '10px' }}
        />
        <button type="submit" style={{ padding: '8px 15px', background: 'green', color: 'white', border: 'none' }}>
          Add
        </button>
      </form>

      <ul style={{ listStyle: 'none', padding: 0 }}>
        {tasks.map(task => (
          <li key={task.id} style={{ 
            background: '#f9f9f9', 
            color: 'black', 
            padding: '10px', 
            marginBottom: '5px', 
            display: 'flex', 
            justifyContent: 'space-between',
            alignItems: 'center'
          }}>
            <div>
              <span style={{ fontWeight: 'bold' }}>{task.title}</span>
              {/* Show who owns the task */}
              <div style={{ fontSize: '12px', color: '#666' }}>
                User: {task.owner}
              </div>
            </div>
            
            <button 
              onClick={() => deleteTask(task.id)} 
              style={{ background: 'red', color: 'white', border: 'none', padding: '5px 10px', cursor: 'pointer' }}
            >
              Delete
            </button>
          </li>
        ))}
        {tasks.length === 0 && <p>No tasks found.</p>}
      </ul>
    </div>
  );
}