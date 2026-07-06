import React from 'react';

function MetricsCards({ metrics }) {
  return (
    <div className="metrics-grid">
      <div className="metric-card total">
        <div className="metric-label">Total Alerts</div>
        <div className="metric-value">{metrics.total_alerts}</div>
        <div className="metric-trend">All-time</div>
      </div>

      <div className="metric-card critical">
        <div className="metric-label">?? Critical</div>
        <div className="metric-value">{metrics.critical_alerts}</div>
        <div className="metric-trend">Active threats</div>
      </div>

      <div className="metric-card major">
        <div className="metric-label">?? Major</div>
        <div className="metric-value">{metrics.major_alerts}</div>
        <div className="metric-trend">High priority</div>
      </div>

      <div className="metric-card minor">
        <div className="metric-label">?? Minor</div>
        <div className="metric-value">{metrics.minor_alerts}</div>
        <div className="metric-trend">Low priority</div>
      </div>

      <div className="metric-card success">
        <div className="metric-label">? Remediated</div>
        <div className="metric-value">{metrics.remediated}</div>
        <div className="metric-trend">Threats resolved</div>
      </div>

      <div className="metric-card remediation">
        <div className="metric-label">Remediation Rate</div>
        <div className="metric-value">{metrics.remediation_rate.toFixed(1)}%</div>
        <div className="metric-trend">Success rate</div>
      </div>

      <div className="metric-card detection-time">
        <div className="metric-label">Avg Detection Time</div>
        <div className="metric-value">{metrics.avg_detection_time_ms.toFixed(0)}ms</div>
        <div className="metric-trend">MTTD</div>
      </div>

      <div className="metric-card response-time">
        <div className="metric-label">Avg Response Time</div>
        <div className="metric-value">{metrics.avg_response_time_ms.toFixed(0)}ms</div>
        <div className="metric-trend">MTTR</div>
      </div>
    </div>
  );
}

export default MetricsCards;
