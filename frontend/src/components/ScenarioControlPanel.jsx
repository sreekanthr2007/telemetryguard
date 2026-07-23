import React from 'react';
import { triggerScenario } from '../api/socket_client';

export default function ScenarioControlPanel({ onAlertGenerated }) {
  const scenarios = [
    { id: 'ATO_HIJACK', name: 'Trigger ATO Session Hijack' },
    { id: 'CREDENTIAL_STUFFING', name: 'Trigger Credential Stuffing' },
    { id: 'MULE_CIRCULAR_FLOW', name: 'Trigger Mule Circular Flow' },
    { id: 'INSIDER_RUBBER_STAMP', name: 'Trigger Insider Misuse' },
    { id: 'CORRELATION_BONUS', name: 'Trigger Cross-Stream Correlation Bonus' },
  ];

  const handleTrigger = async (id) => {
    try {
      const res = await triggerScenario(id);
      if (res.alerts && res.alerts.length > 0) {
        onAlertGenerated(res.alerts[0]);
      }
    } catch (e) {
      console.error("Failed to trigger scenario", e);
    }
  };

  return (
    <div className="bg-slate-900 border border-slate-800 p-4 rounded-xl shadow-lg flex items-center justify-between">
      <div>
        <h3 className="text-sm font-bold text-white flex items-center space-x-2">
          <span>⚡ Live Demo Scenario Control Bar</span>
        </h3>
        <p className="text-xs text-slate-400">Click a scenario button to replay synthetic attack events live to the pipeline</p>
      </div>

      <div className="flex space-x-2">
        {scenarios.map((sc) => (
          <button
            key={sc.id}
            onClick={() => handleTrigger(sc.id)}
            className="px-3 py-1.5 bg-cyan-600/20 hover:bg-cyan-600/40 text-cyan-300 border border-cyan-500/30 rounded-lg text-xs font-semibold transition-all"
          >
            {sc.name}
          </button>
        ))}
      </div>
    </div>
  );
}
