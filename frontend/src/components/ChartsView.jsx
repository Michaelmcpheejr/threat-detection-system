import React, { useState, useEffect } from 'react';
import { PieChart, Pie, Cell, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function ChartsView() {
  const [severityData, setSeverityData] = useState([]);
  const [timelineData, setTimelineData] = useState([]);
  const [riskData, setRiskData] = useState([]);

  useEffect(() => {
    fetchChartData();
  }, []);

  const fetchChartData = async () => {
    try {
      const alertsRes = await fetch('http://localhost:8000/api/alerts?limit=100');
      const alerts = await alertsRes.json();

      const critical = alerts.filter(a => a.severity === 'Critical').length;
      const major = alerts.filter(a => a.severity === 'Major').length;
      const minor = alerts.filter(a => a.severity === 'Minor').length;

      setSeverityData([
        { name: 'Critical', value: critical, fill: '#ff4444' },
        { name: 'Major', value: major, fill: '#ffaa00' },
        { name: 'Minor', value: minor, fill: '#44ff44' }
      ]);

      const now = new Date();
      const timeline = [];
      for (let i = 5; i >= 0; i--) {
        const hour = new Date(now.getTime() - i * 60 * 60 * 1000);
        const hourStr = hour.getHours() + ':00';
        const count = alerts.filter(a => {
          const alertTime = new Date(a.detection_timestamp);
          return alertTime.getHours() === hour.getHours();
        }).length;
        timeline.push({ time: hourStr, alerts: count });
      }
      setTimelineData(timeline);

      const invRes = await fetch('http://localhost:8000/api/investigations?limit=50');
      const investigations = await invRes.json();
      const riskTrend = investigations
        .sort((a, b) => new Date(a.started_at) - new Date(b.started_at))
        .slice(-6)
        .map((inv, idx) => ({
          time: 'Inv ' + (idx + 1),
          risk: inv.risk_score || 0
        }));
      setRiskData(riskTrend);
    } catch (error) {
      console.error('Error fetching chart data:', error);
    }
  };

  return (
    <div className="charts-view">
      <div className="charts-grid">
        <div className="chart-card">
          <h3>Threat Severity Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie data={severityData} cx="50%" cy="50%" labelLine={false} label={({ name, value }) => name + ': ' + value} outerRadius={80} fill="#8884d8" dataKey="value">
                {severityData.map((entry, index) => (
                  <Cell key={'cell-' + index} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <h3>Alerts Over Time (Last 6 Hours)</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={timelineData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#444" />
              <XAxis dataKey="time" stroke="#aaa" />
              <YAxis stroke="#aaa" />
              <Tooltip contentStyle={{ backgroundColor: '#1a1a2e', border: '1px solid #00d4ff' }} />
              <Line type="monotone" dataKey="alerts" stroke="#00d4ff" dot={{ fill: '#00d4ff' }} strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        <div className="chart-card">
          <h3>Risk Score Trend</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={riskData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#444" />
              <XAxis dataKey="time" stroke="#aaa" />
              <YAxis stroke="#aaa" domain={[0, 10]} />
              <Tooltip contentStyle={{ backgroundColor: '#1a1a2e', border: '1px solid #ff4444' }} />
              <Line type="monotone" dataKey="risk" stroke="#ff4444" dot={{ fill: '#ff4444' }} strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}

export default ChartsView;
