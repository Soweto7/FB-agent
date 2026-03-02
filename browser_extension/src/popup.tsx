import React, { useState } from 'react';
import Logo from './Logo';

const Popup = () => {
  const [command, setCommand] = useState('');
  const [isConnected, setIsConnected] = useState(true);
  const [history, setHistory] = useState([
    { id: 1, text: 'Sent message to John', status: 'success' },
    { id: 2, text: 'Drafted birthday post', status: 'success' }
  ]);

  const sendCommand = async () => {
    try {
      const response = await fetch('http://localhost:8001/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'high_level', params: { command } })
      });
      const data = await response.json();
      setHistory([{ id: Date.now(), text: command, status: data.status }, ...history]);
    } catch (err) {
      console.error("Failed to execute:", err);
      setIsConnected(false);
    }
  };

  return (
    <div style={{ padding: '0', width: '350px', backgroundColor: '#0f172a', color: '#f8fafc', fontFamily: 'Inter, sans-serif' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '15px', borderBottom: '1px solid #334155' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
          <Logo size={28} />
          <span style={{ fontWeight: 'bold', fontSize: '18px', letterSpacing: '-0.5px' }}>AI Operator</span>
        </div>
        <div style={{ cursor: 'pointer', color: '#94a3b8' }}>⚙️</div>
      </div>

      <div style={{ padding: '15px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '6px', fontSize: '12px', color: '#22d3ee', marginBottom: '15px', fontWeight: '500' }}>
          <div style={{ width: '8px', height: '8px', backgroundColor: isConnected ? '#22c55e' : '#ef4444', borderRadius: '50%', boxShadow: isConnected ? '0 0 8px #22c55e' : 'none' }}></div>
          Local Executor: {isConnected ? 'Connected' : 'Disconnected'}
        </div>

        <textarea
          value={command}
          onChange={(e) => setCommand(e.target.value)}
          placeholder="What would you like me to do? (e.g., 'Draft a birthday post for Sarah')"
          style={{ width: '100%', height: '120px', backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '12px', color: 'white', padding: '12px', marginBottom: '15px', resize: 'none', fontSize: '14px', outline: 'none' }}
        />

        <button
          onClick={sendCommand}
          style={{ width: '100%', backgroundColor: '#135bec', color: 'white', border: 'none', padding: '14px', borderRadius: '12px', fontWeight: 'bold', cursor: 'pointer', fontSize: '15px', transition: 'all 0.2s', boxShadow: '0 4px 12px rgba(19, 91, 236, 0.3)' }}
          onMouseOver={(e) => e.currentTarget.style.backgroundColor = '#1e66f5'}
          onMouseOut={(e) => e.currentTarget.style.backgroundColor = '#135bec'}
        >
          Execute Command
        </button>

        <div style={{ marginTop: '25px' }}>
          <h3 style={{ fontSize: '14px', marginBottom: '12px', color: '#94a3b8', textTransform: 'uppercase', letterSpacing: '1px' }}>Recent Activity</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
            {history.map(item => (
              <div key={item.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '12px', backgroundColor: '#1e293b', borderRadius: '8px', border: '1px solid #334155', fontSize: '13px' }}>
                <span style={{ color: '#e2e8f0' }}>{item.text}</span>
                <span style={{ color: item.status === 'success' ? '#22c55e' : '#ef4444', fontWeight: 'bold' }}>
                  {item.status === 'success' ? '✓' : '✗'}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Popup;
