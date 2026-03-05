import React, { useState, useEffect } from 'react';
import Logo from './Logo';
import { Settings, Play, CheckCircle2, XCircle, Loader2, History, Globe, ShieldCheck } from 'lucide-react';

interface ActivityItem {
  id: number;
  text: string;
  status: 'success' | 'error' | 'loading';
  timestamp: string;
}

const Popup = () => {
  const [command, setCommand] = useState('');
  const [isConnected, setIsConnected] = useState(true);
  const [isExecuting, setIsExecuting] = useState(false);
  const [history, setHistory] = useState<ActivityItem[]>([
    { id: 1, text: 'Sent message to John', status: 'success', timestamp: '2m ago' },
    { id: 2, text: 'Drafted birthday post', status: 'success', timestamp: '15m ago' }
  ]);

  const checkConnection = async () => {
    try {
      const response = await fetch('http://localhost:8001/execute', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ action: 'wait', params: { timeout: 10 } })
      });
      setIsConnected(response.ok);
    } catch (err) {
      setIsConnected(false);
    }
  };

  useEffect(() => {
    checkConnection();
    const interval = setInterval(checkConnection, 5000);
    return () => clearInterval(interval);
  }, []);

  const sendCommand = async () => {
    if (!command.trim()) return;

    setIsExecuting(true);
    const newId = Date.now();
    const newActivity: ActivityItem = { id: newId, text: command, status: 'loading', timestamp: 'Just now' };
    setHistory([newActivity, ...history]);

    try {
      const response = await fetch('http://localhost:8001/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'high_level', params: { command } })
      });
      const data = await response.json();
      setHistory(prev => prev.map(item => item.id === newId ? { ...item, status: data.status === 'success' ? 'success' : 'error' } : item));
    } catch (err) {
      setHistory(prev => prev.map(item => item.id === newId ? { ...item, status: 'error' } : item));
    } finally {
      setIsExecuting(false);
      setCommand('');
    }
  };

  return (
    <div style={{ padding: '0', width: '380px', backgroundColor: '#0f172a', color: '#f8fafc', fontFamily: '"Inter", sans-serif', boxSizing: 'border-box' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '16px 20px', borderBottom: '1px solid #1e293b' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <Logo size={32} />
          <div>
            <div style={{ fontWeight: '800', fontSize: '18px', letterSpacing: '-0.5px', color: '#fff' }}>AI Operator</div>
            <div style={{ fontSize: '10px', color: '#94a3b8', textTransform: 'uppercase', fontWeight: '600' }}>v1.1.0 Pro</div>
          </div>
        </div>
        <div style={{ display: 'flex', gap: '12px' }}>
          <ShieldCheck size={18} style={{ color: '#22d3ee' }} />
          <Settings size={18} style={{ color: '#94a3b8', cursor: 'pointer' }} />
        </div>
      </div>

      <div style={{ padding: '20px' }}>
        <div style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', fontSize: '11px', backgroundColor: isConnected ? 'rgba(34, 197, 94, 0.1)' : 'rgba(239, 68, 68, 0.1)', color: isConnected ? '#4ade80' : '#f87171', padding: '4px 10px', borderRadius: '20px', marginBottom: '20px', fontWeight: '600', border: '1px solid ' + (isConnected ? 'rgba(34, 197, 94, 0.2)' : 'rgba(239, 68, 68, 0.2)') }}>
          <div style={{ width: '6px', height: '6px', backgroundColor: isConnected ? '#22c55e' : '#ef4444', borderRadius: '50%', boxShadow: isConnected ? '0 0 8px #22c55e' : 'none' }}></div>
          {isConnected ? 'LOCAL EXECUTOR READY' : 'LOCAL EXECUTOR OFFLINE'}
        </div>

        <div style={{ position: 'relative', marginBottom: '16px' }}>
          <textarea value={command} onChange={(e) => setCommand(e.target.value)} disabled={isExecuting || !isConnected} placeholder="Describe what you want to do..." style={{ width: '100%', height: '110px', backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '16px', color: '#fff', padding: '14px', resize: 'none', fontSize: '14px', outline: 'none', boxSizing: 'border-box' }} />
          <Globe size={14} style={{ position: 'absolute', bottom: '12px', right: '12px', color: '#475569' }} />
        </div>

        <button onClick={sendCommand} disabled={isExecuting || !isConnected || !command.trim()} style={{ width: '100%', backgroundColor: isExecuting ? '#1e293b' : '#135bec', color: '#fff', border: 'none', padding: '14px', borderRadius: '16px', fontWeight: '700', cursor: (isExecuting || !isConnected || !command.trim()) ? 'not-allowed' : 'pointer', fontSize: '15px', boxShadow: isExecuting ? 'none' : '0 8px 16px -4px rgba(19, 91, 236, 0.4)', display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '10px' }}>
          {isExecuting ? (<><Loader2 size={18} style={{ animation: 'spin 1s linear infinite' }} />Executing...</>) : (<><Play size={18} fill="currentColor" />Run Agent</>)}
        </button>

        <style>{`@keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }`}</style>

        <div style={{ marginTop: '28px' }}>
          <h3 style={{ fontSize: '12px', color: '#64748b', textTransform: 'uppercase', letterSpacing: '1px', fontWeight: '700', display: 'flex', alignItems: 'center', gap: '6px', marginBottom: '14px' }}><History size={14} />Recent Activity</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', maxHeight: '180px', overflowY: 'auto' }}>
            {history.map(item => (
              <div key={item.id} style={{ display: 'flex', alignItems: 'flex-start', gap: '12px', padding: '14px', backgroundColor: '#1e293b', borderRadius: '12px', border: '1px solid #334155' }}>
                <div>
                  {item.status === 'success' && <CheckCircle2 size={16} color="#22c55e" />}
                  {item.status === 'error' && <XCircle size={16} color="#ef4444" />}
                  {item.status === 'loading' && <Loader2 size={16} color="#22d3ee" style={{ animation: 'spin 1s linear infinite' }} />}
                </div>
                <div style={{ flex: 1 }}>
                  <div style={{ color: '#e2e8f0', fontSize: '13px', fontWeight: '500' }}>{item.text}</div>
                  <div style={{ color: '#64748b', fontSize: '11px', marginTop: '4px' }}>{item.timestamp}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Popup;
