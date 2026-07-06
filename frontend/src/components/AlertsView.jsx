import React, { useState, useEffect } from 'react';
import AlertTable from './AlertTable';

function AlertsView() {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('All');

  useEffect(() => {
    fetchAlerts();
  }, [filter]);

  const fetchAlerts = async () => {
    try {
      let url = 'http://localhost:8000/api/alerts?limit=100';
      const res = await fetch(url);
      let data = await res.json();
      
      if (!Array.isArray(data)) {
        data = [];
      }
      
      if (filter !== 'All') {
        data = data.filter(alert => alert.severity === filter);
      }
      
      setAlerts(data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching alerts:', error);
      setAlerts([]);
      setLoading(false);
    }
  };

  return (
    <div className="alerts-view">
      <div className="view-controls">
        <h2>Alert Feed</h2>
        <div className="filter-buttons">
          {['All', 'Critical', 'Major', 'Minor'].map((severity) => (
            <button
              key={severity}
              className={filter === severity ? 'filter-btn active' : 'filter-btn'}
              onClick={() => setFilter(severity)}
            >
              {severity}
            </button>
          ))}
        </div>
      </div>

      {loading ? (
        <div className="loading">Loading alerts...</div>
      ) : (
        <AlertTable alerts={alerts} />
      )}
    </div>
  );
}

export default AlertsView;
