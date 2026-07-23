import React from 'react';

export default function SocAlertQueueView({ alerts, onSelectAlert }) {
  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-xl">
      <div className="p-4 border-b border-slate-800 flex justify-between items-center">
        <h2 className="text-base font-bold text-white">SOC Live Incident Triage Queue</h2>
        <span className="text-xs bg-slate-800 text-slate-300 px-3 py-1 rounded-full font-mono">{alerts.length} Alerts Active</span>
      </div>

      <table className="w-full text-left text-xs text-slate-300">
        <thead className="bg-slate-950 text-slate-400 uppercase font-mono border-b border-slate-800">
          <tr>
            <th className="p-3">Alert ID</th>
            <th className="p-3">Entity ID</th>
            <th className="p-3">Composite Risk Score</th>
            <th className="p-3">Risk Tier</th>
            <th className="p-3">Recommended Action</th>
            <th className="p-3">Detectors Fired</th>
            <th className="p-3 text-right">Action</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-800/50">
          {alerts.length === 0 ? (
            <tr>
              <td colSpan={7} className="p-8 text-center text-slate-500 font-mono">
                No active threat alerts in queue. Click a demo scenario trigger above to simulate telemetry stream events.
              </td>
            </tr>
          ) : (
            alerts.map((alt) => (
              <tr key={alt.alert_id} className="hover:bg-slate-800/40 transition-colors cursor-pointer" onClick={() => onSelectAlert(alt)}>
                <td className="p-3 font-mono text-cyan-400 font-semibold">{alt.alert_id}</td>
                <td className="p-3 text-white font-medium">{alt.entity_id}</td>
                <td className="p-3">
                  <span className={`font-black text-sm ${alt.composite_score >= 70 ? 'text-rose-400' : 'text-amber-400'}`}>
                    {alt.composite_score} / 100
                  </span>
                  {alt.correlation_bonus > 0 && (
                    <span className="ml-2 text-xs font-bold text-amber-400 bg-amber-400/10 px-1.5 py-0.5 rounded">+15 Correlation</span>
                  )}
                </td>
                <td className="p-3">
                  <span className="uppercase font-semibold text-slate-200">{alt.risk_tier}</span>
                </td>
                <td className="p-3 font-mono text-emerald-400">{alt.recommended_action}</td>
                <td className="p-3">
                  {alt.detectors_fired?.map((d) => d.detector_name.replace("_detector", "")).join(", ")}
                </td>
                <td className="p-3 text-right">
                  <button className="text-cyan-400 hover:underline">Investigate →</button>
                </td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}
