import React from 'react';

const Logo = ({ size = 24 }: { size?: number }) => (
  <svg width={size} height={size} viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
    <circle cx="50" cy="50" r="45" stroke="#135bec" strokeWidth="2" />
    <circle cx="50" cy="50" r="30" stroke="#135bec" strokeWidth="1" strokeDasharray="4 4" />
    <circle cx="50" cy="50" r="10" fill="#22d3ee">
      <animate attributeName="opacity" values="0.6;1;0.6" dur="2s" repeatCount="indefinite" />
    </circle>
    <path d="M50 40 L50 10 M50 60 L50 90 M40 50 L10 50 M60 50 L90 50" stroke="#135bec" strokeWidth="1" />
    <circle cx="50" cy="10" r="2" fill="#22d3ee" />
    <circle cx="50" cy="90" r="2" fill="#22d3ee" />
    <circle cx="10" cy="50" r="2" fill="#22d3ee" />
    <circle cx="90" cy="50" r="2" fill="#22d3ee" />
  </svg>
);

export default Logo;
