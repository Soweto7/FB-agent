import React, { useState } from 'react';

const Popup = () => {
  const [command, setCommand] = useState('');

  const sendCommand = async () => {
    console.log("Sending command:", command);
    // Logic to send command to local agent
  };

  return (
    <div style={{ padding: '20px', width: '300px' }}>
      <h1>AI Operator</h1>
      <textarea
        value={command}
        onChange={(e) => setCommand(e.target.value)}
        placeholder="Enter command..."
      />
      <button onClick={sendCommand}>Execute</button>
    </div>
  );
};

export default Popup;
