from datetime import datetime, timedelta
import uuid
import json
from sqlalchemy.orm import Session
from models.investigation import Investigation
from models.event import Event
from models.alert import Alert
from database.db import SessionLocal

class InvestigationModule:
    """Investigates alerts and correlates events"""
    
    def __init__(self, db: Session = None):
        self.db = db or SessionLocal()
    
    def analyze_alert(self, alert_id: str) -> dict:
        """Analyze an alert and create investigation"""
        alert = self.db.query(Alert).filter(Alert.id == alert_id).first()
        
        if not alert:
            return {'created': False, 'error': 'Alert not found'}
        
        timeline = self.build_timeline(alert.user_id)
        correlated_events = self.find_correlated_events(alert.user_id, alert.alert_type)
        risk_score = self.calculate_risk_score(alert.severity, len(correlated_events))
        findings = self.generate_findings(alert, correlated_events)
        
        try:
            investigation_id = uuid.uuid4()
            
            investigation = Investigation(
                id=investigation_id,
                alert_id=alert_id,
                investigator='System',
                status='Completed',
                timeline=json.dumps(timeline),
                correlated_events=correlated_events,
                findings=findings,
                risk_score=risk_score,
                conclusion=self.generate_conclusion(alert, risk_score),
                started_at=datetime.utcnow(),
                completed_at=datetime.utcnow()
            )
            
            self.db.add(investigation)
            self.db.commit()
            self.db.refresh(investigation)
            
            return {
                'created': True,
                'investigation_id': str(investigation_id),
                'risk_score': risk_score,
                'conclusion': investigation.conclusion
            }
        except Exception as e:
            self.db.rollback()
            return {'created': False, 'error': str(e)}
    
    def build_timeline(self, user_id: int) -> list:
        """Build timeline of events for a user"""
        events = self.db.query(Event).filter(
            Event.user_id == user_id,
            Event.timestamp >= datetime.utcnow() - timedelta(hours=1)
        ).order_by(Event.timestamp).all()
        
        timeline = []
        for event in events:
            timeline.append({
                'time': event.timestamp.isoformat(),
                'event_type': event.event_type,
                'source_ip': event.source_ip,
                'location': event.location,
                'success': event.success
            })
        
        return timeline
    
    def find_correlated_events(self, user_id: int, alert_type: str) -> list:
        """Find events correlated with the alert"""
        cutoff_time = datetime.utcnow() - timedelta(hours=1)
        
        correlated = self.db.query(Event).filter(
            Event.user_id == user_id,
            Event.timestamp >= cutoff_time
        ).all()
        
        return [event.id for event in correlated]
    
    def calculate_risk_score(self, severity: str, event_count: int) -> float:
        """Calculate risk score based on severity and event count"""
        severity_scores = {
            'Critical': 9.0,
            'Major': 7.0,
            'Minor': 3.0
        }
        
        base_score = severity_scores.get(severity, 5.0)
        event_multiplier = 1.0 + (event_count * 0.1)
        
        risk_score = min(base_score * event_multiplier, 10.0)
        return round(risk_score, 1)
    
    def generate_findings(self, alert: Alert, correlated_events: list) -> str:
        """Generate investigation findings"""
        findings = f"Alert Type: {alert.alert_type}\n"
        findings += f"Severity: {alert.severity}\n"
        findings += f"Correlated Events: {len(correlated_events)}\n"
        findings += f"Description: {alert.description}"
        return findings
    
    def generate_conclusion(self, alert: Alert, risk_score: float) -> str:
        """Generate investigation conclusion"""
        if risk_score >= 8.0:
            return f"HIGH RISK: {alert.alert_type} confirmed. Immediate response required."
        elif risk_score >= 5.0:
            return f"MEDIUM RISK: {alert.alert_type} detected. Investigation recommended."
        else:
            return f"LOW RISK: {alert.alert_type} detected. Monitor for escalation."

investigation_module = InvestigationModule()
