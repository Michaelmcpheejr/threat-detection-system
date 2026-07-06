import React, { useState, useEffect } from 'react';

function ResponseLog() {
  const [responses, setResponses] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchResponses();
  }, []);

  const fetchResponses = async () => {
    try {
      const res = await fetch('http://localhost:8000/api/responses?limit=50');
      const data = await res.json();
      setResponses(data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching responses:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading response log...</div>;
  }

  return (
    <div className="response-log">
      <h2>Remediation Actions Log</h2>
      <div className="response-items">
        {responses.length === 0 ? (
          <div className="no-data">No responses yet</div>
        ) : (
          responses.map((response) => (
            <div key={response.id} className="response-item">
              <div className="response-header">
                <span className="action-type">{response.action_type}</span>
                <span className={'action-status ' + response.action_status.toLowerCase()}>
                  {response.action_status}
                </span>
              </div>
              <div className="response-details">
                <p><strong>Alert ID:</strong> {response.alert_id}</p>
                <p><strong>Action:</strong> {response.action_description}</p>
                <p><strong>Executed By:</strong> {response.executed_by || 'System'}</p>
                <p><strong>Executed At:</strong> {new Date(response.executed_at).toLocaleString()}</p>
              </div>
              <div className="response-remediation">
                <h4>Remediation Details (Production Equivalent):</h4>
                <ul>
                  {response.action_type === 'reset_password' && (
                    <>
                      <li>? Generate temporary password</li>
                      <li>? Call Microsoft Graph API: POST /users/resetPassword</li>
                      <li>? Send password reset email to user</li>
                      <li>? Force re-authentication on next login</li>
                      <li>? Log action in audit trail</li>
                    </>
                  )}
                  {response.action_type === 'revoke_sessions' && (
                    <>
                      <li>? Query all active sessions for user</li>
                      <li>? Call Microsoft Graph API: POST /sessions/revoke</li>
                      <li>? Invalidate all refresh tokens</li>
                      <li>? Terminate all open connections</li>
                      <li>? Log action in audit trail</li>
                    </>
                  )}
                  {response.action_type === 'escalate_immediately' && (
                    <>
                      <li>? Send Slack/Email alert to Security Team</li>
                      <li>? Create incident ticket in ServiceNow</li>
                      <li>? Assign to on-call security engineer</li>
                      <li>? Set priority: CRITICAL</li>
                      <li>? Log action in audit trail</li>
                    </>
                  )}
                  {response.action_type === 'log_event' && (
                    <>
                      <li>? Write to centralized audit log</li>
                      <li>? Store in SIEM (Splunk/Elastic)</li>
                      <li>? Create dashboard alert</li>
                      <li>? Retain for compliance (7+ years)</li>
                    </>
                  )}
                </ul>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default ResponseLog;
