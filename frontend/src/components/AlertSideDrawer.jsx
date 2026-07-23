import React from 'react';

export default function AlertSideDrawer({ alert, onClose }) {
  if (!alert) return null;

  return (
    <div className="fixed inset-y-0 right-0 w-96 bg-slate-900 border-l border-slate-800 p-6 shadow-2xl z-50 flex flex-col justify-between">
      <div>
        <div className="flex justify-between items-center pb-4 border-b border-slate-800">
          <h2 className="text-lg font-bold text-white">Alert Detail Breakdown</h2>
          <button onClick={onClose} className="text-slate-400 hover:text-white text-xl">✕</button>
        </div>

        <div className="mt-4 space-y-4">
          <div>
            <span className="text-xs text-slate-400 uppercase">Alert ID</span>
            <p className="font-mono text-cyan-400 text-sm font-semibold">{alert.alert_id}</p>
          </div>

          <div>
            <span className="text-xs text-slate-400 uppercase">Entity ID</span>
            <p className="text-white text-sm font-medium">{alert.entity_id}</p>
          </div>

          <div className="flex space-x-4">
            <div>
              <span className="text-xs text-slate-400 uppercase">Composite Score</span>
              <p className="text-2xl font-black text-rose-400">{alert.composite_score} / 100</p>
            </div>
            {alert.correlation_bonus > 0 && (
              <div>
                <span className="text-xs text-amber-400 uppercase">Correlation Bonus</span>
                <p className="text-lg font-bold text-amber-400">+{alert.correlation_bonus}</p>
              </div>
            )}
          </div>

          <div>
            <span className="text-xs text-slate-400 uppercase">AI Explanation Rationale</span>
            <div className="mt-1 p-3 bg-slate-950 border border-slate-800 rounded-lg text-xs text-slate-300 leading-relaxed">
              {alert.ai_explanation || "No explanation narrative generated."}
            </div>
          </div>

          <div>
            <span className="text-xs text-slate-400 uppercase">Detectors Fired</span>
            <div className="mt-2 space-y-2">
              {alert.detectors_fired?.map((det, idx) => (
                <div key={idx} className="p-2 bg-slate-800/50 rounded border border-slate-700/50 text-xs">
                  <div className="flex justify-between text-slate-200 font-semibold">
                    <span>{det.detector_name}</span>
                    <span className="text-rose-400">{det.score} pts</span>
                  </div>
                  <ul className="mt-1 text-slate-400 list-disc list-inside">
                    {det.reasons.map((r, rIdx) => (
                      <li key={rIdx}>{r}</li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      <div className="pt-4 border-t border-slate-800 flex space-x-2">
        <button className="flex-1 bg-emerald-600 hover:bg-emerald-500 text-white font-medium py-2 rounded text-xs">Approve</button>
        <button className="flex-1 bg-rose-600 hover:bg-rose-500 text-white font-medium py-2 rounded text-xs">Block Entity</button>
      </div>
    </div>
  );
}
