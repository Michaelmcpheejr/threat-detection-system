import React, { useState, useEffect } from 'react';

function InvestigationsView() {
  const [investigations, setInvestigations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchInvestigations();
  }, []);

  const fetchInvestigations = async () => {
    try {
      const res = await fetch('http://localhost:8000/api/investigations?limit=50');
      const data = await res.json();
      setInvestigations(data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching investigations:', error);
      setLoading(false);
    }
  };

  return (
    <div className="investigations-view">
      <h2>Investigations</h2>
      
      {loading ? (
        <div className="loading">Loading investigations...</div>
      ) : investigations.length === 0 ? (
        <div className="no-data">No investigations yet</div>
      ) : (
        <div className="investigations-grid">
          {investigations.map((inv) => {
            const invStatus = inv.status ? inv.status.toLowerCase() : 'unknown';
            return (
              <div key={inv.id} className="investigation-card">
                <div className="investigation-header">
                  <span className={'status-badge ' + invStatus}>
                    {inv.status}
                  </span>
                </div>
                <div className="investigation-content">
                  <p><strong>Alert:</strong> {inv.alert_id}</p>
                  <p><strong>Investigator:</strong> {inv.investigator || 'System'}</p>
                  <p><strong>Risk Score:</strong> {inv.risk_score ? inv.risk_score.toFixed(1) : 'N/A'}</p>
                  <p><strong>Started:</strong> {new Date(inv.started_at).toLocaleString()}</p>
                  {inv.findings && <p><strong>Findings:</strong> {inv.findings}</p>}
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}

export default InvestigationsView;
