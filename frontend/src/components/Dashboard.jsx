import React, { useState, useEffect } from 'react';
import '../App.css';
import MetricsCards from './MetricsCards';
import AlertTable from './AlertTable';
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip } from 'recharts';

function Dashboard() {
  const [metrics, setMetrics] = useState(null);
  const [alerts, setAlerts] = useState([]);
  const [severityData, setSeverityData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchData = async () => {
    try {
      const metricsRes = await fetch('http://localhost:8000/api/metrics');
      const metricsData = await metricsRes.json();
      setMetrics(metricsData);

      const alertsRes = await fetch('http://localhost:8000/api/alerts?limit=10');
      const alertsData = await alertsRes.json();
      setAlerts(alertsData);

      const critical = alertsData.filter(a => a.severity === 'Critical').length;
      const major = alertsData.filter(a => a.severity === 'Major').length;
      const minor = alertsData.filter(a => a.severity === 'Minor').length;

      setSeverityData([
        { name: 'Critical', value: critical, fill: '#ff4444' },
        { name: 'Major', value: major, fill: '#ffaa00' },
        { name: 'Minor', value: minor, fill: '#44ff44' }
      ]);

      setLoading(false);
    } catch (error) {
      console.error('Error fetching data:', error);
      setLoading(false);
    }
  };

  if (loading && !metrics) {
    return <div className="loading">Loading system data...</div>;
  }

  return (
    <div className="dashboard">
      <div className="dashboard-section">
        <h2>System Metrics</h2>
        {metrics && <MetricsCards metrics={metrics} />}
      </div>

      <div className="dashboard-section dashboard-row">
        <div className="chart-card dashboard-chart">
          <h3>Threat Severity Distribution</h3>
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie data={severityData} cx="50%" cy="50%" labelLine={false} label={({ name, value }) => name + ': ' + value} outerRadius={70} fill="#8884d8" dataKey="value">
                {severityData.map((entry, index) => (
                  <Cell key={'cell-' + index} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="dashboard-section">
        <h2>Recent Alerts</h2>
        <AlertTable alerts={alerts} />
      </div>
    </div>
  );
}

export default Dashboard;
