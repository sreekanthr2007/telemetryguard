import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import ScenarioControlPanel from './components/ScenarioControlPanel';
import AlertSideDrawer from './components/AlertSideDrawer';
import SocAlertQueueView from './views/SocAlertQueueView';
import { connectWebSocket } from './api/socket_client';

export default function App() {
  const [activeTab, setActiveTab] = useState('queue');
  const [alerts, setAlerts] = useState([]);
  const [selectedAlert, setSelectedAlert] = useState(null);

  useEffect(() => {
    const ws = connectWebSocket((newAlert) => {
      setAlerts((prev) => [newAlert, ...prev]);
    });
    return () => ws.close();
  }, []);

  const handleAlertGenerated = (newAlert) => {
    setAlerts((prev) => [newAlert, ...prev]);
    setSelectedAlert(newAlert);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col font-sans">
      <Navbar activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="flex-1 p-6 space-y-6 max-w-7xl w-full mx-auto">
        <ScenarioControlPanel onAlertGenerated={handleAlertGenerated} />

        {activeTab === 'queue' && (
          <SocAlertQueueView alerts={alerts} onSelectAlert={setSelectedAlert} />
        )}

        {activeTab !== 'queue' && (
          <div className="bg-slate-900 border border-slate-800 p-8 rounded-xl text-center text-slate-400">
            <h2 className="text-lg font-bold text-white uppercase">{activeTab} View Scaffolded</h2>
            <p className="text-xs mt-2">Assigned to team module engineers. Ready for custom component extensions.</p>
          </div>
        )}
      </main>

      <AlertSideDrawer alert={selectedAlert} onClose={() => setSelectedAlert(null)} />
    </div>
  );
}
