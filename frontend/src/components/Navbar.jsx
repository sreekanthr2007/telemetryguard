import React from 'react';

export default function Navbar({ activeTab, setActiveTab }) {
  const navItems = [
    { id: 'queue', label: 'SOC Alert Queue' },
    { id: 'entity', label: 'Entity Investigation' },
    { id: 'graph', label: 'Network Graph' },
    { id: 'compliance', label: 'Compliance Review' },
    { id: 'manager', label: 'Manager Report' },
    { id: 'health', label: 'Detector Health' },
  ];

  return (
    <header className="bg-slate-900 border-b border-slate-800 px-6 py-4 flex items-center justify-between">
      <div className="flex items-center space-x-3">
        <div className="w-8 h-8 rounded-lg bg-cyan-500 flex items-center justify-center font-bold text-slate-950">
          TG
        </div>
        <div>
          <h1 className="text-xl font-bold text-white tracking-wide">TelemetryGuard</h1>
          <p className="text-xs text-slate-400">Bank of Maharashtra — AI Telemetry Correlation Radar</p>
        </div>
      </div>

      <nav className="flex space-x-2">
        {navItems.map((item) => (
          <button
            key={item.id}
            onClick={() => setActiveTab(item.id)}
            className={`px-4 py-2 text-sm font-medium rounded-lg transition-all ${
              activeTab === item.id
                ? 'bg-cyan-500/10 text-cyan-400 border border-cyan-500/30'
                : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800'
            }`}
          >
            {item.label}
          </button>
        ))}
      </nav>

      <div className="flex items-center space-x-3">
        <span className="flex h-2.5 w-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
        <span className="text-xs text-slate-300 font-mono">SYSTEM ONLINE</span>
      </div>
    </header>
  );
}
