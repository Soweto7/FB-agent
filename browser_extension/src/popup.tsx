import React, { useState } from 'react';

const Popup = () => {
  const [command, setCommand] = useState('');
  const [isConnected, setIsConnected] = useState(true);
  const [history, setHistory] = useState([
    { id: 1, text: 'Sent message to John', status: 'success' },
    { id: 2, text: 'Drafted birthday post', status: 'success' }
  ]);

  const sendCommand = async () => {
    console.log("Sending command:", command);
    // Logic to send command to local agent
  };

  return (
    <div style={{ padding: '0', width: '350px', backgroundColor: '#0f172a', color: '#f8fafc', fontFamily: 'Inter, sans-serif' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '15px', borderBottom: '1px solid #334155' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
          <div style={{ width: '24px', height: '24px', backgroundColor: '#135bec', borderRadius: '50%' }}></div>
          <span style={{ fontWeight: 'bold' }}>AI Operator</span>
        </div>
        <div style={{ cursor: 'pointer' }}>⚙️</div>
      </div>

      <div style={{ padding: '15px' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '6px', fontSize: '12px', color: '#94a3b8', marginBottom: '15px' }}>
          <div style={{ width: '8px', height: '8px', backgroundColor: isConnected ? '#22c55e' : '#ef4444', borderRadius: '50%' }}></div>
          Local Executor: {isConnected ? 'Connected' : 'Disconnected'}
        </div>

        <textarea
          value={command}
          onChange={(e) => setCommand(e.target.value)}
          placeholder="What would you like me to do? (e.g., 'Draft a birthday post for Sarah')"
          style={{ width: '100%', height: '100px', backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '8px', color: 'white', padding: '10px', marginBottom: '15px', resize: 'none' }}
        />

        <button
          onClick={sendCommand}
          style={{ width: '100%', backgroundColor: '#135bec', color: 'white', border: 'none', padding: '12px', borderRadius: '8px', fontWeight: 'bold', cursor: 'pointer' }}
        >
          Execute
        </button>

        <div style={{ marginTop: '20px' }}>
          <h3 style={{ fontSize: '14px', marginBottom: '10px' }}>Recent Activity</h3>
          {history.map(item => (
            <div key={item.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 0', borderBottom: '1px solid #334155', fontSize: '13px' }}>
              <span>{item.text}</span>
              <span style={{ color: '#22c55e' }}>✓</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default Popup;
