import React from 'react';

function AlertTable({ alerts }) {
  if (!alerts || alerts.length === 0) {
    return <div className="no-alerts">No alerts. System is healthy.</div>;
  }

  return (
    <div className="alert-table-wrapper">
      <table className="alert-table">
        <thead>
          <tr>
            <th>Timestamp</th>
            <th>Alert Type</th>
            <th>User</th>
            <th>Severity</th>
            <th>Status</th>
            <th>Detection Time</th>
          </tr>
        </thead>
        <tbody>
          {alerts.map((alert) => {
            const severityClass = 'severity-' + alert.severity.toLowerCase();
            return (
              <tr key={alert.id} className={severityClass}>
                <td>{new Date(alert.detection_timestamp).toLocaleString()}</td>
                <td className="alert-type">{alert.alert_type}</td>
                <td>User {alert.user_id}</td>
                <td>
                  <span className={'severity-badge ' + alert.severity.toLowerCase()}>
                    {alert.severity}
                  </span>
                </td>
                <td className="status-badge">{alert.status}</td>
                <td>{alert.detection_time_ms ? alert.detection_time_ms.toFixed(0) : '-'}ms</td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}

export default AlertTable;
