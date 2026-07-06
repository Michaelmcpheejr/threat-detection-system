from datetime import datetime, timedelta
import uuid
from sqlalchemy.orm import Session
from models.alert import Alert
from models.event import Event
from models.investigation import Investigation
from models.response import Response
from database.db import SessionLocal

class DetectionModule:
    """Detects identity-based threats from events"""
    
    def __init__(self, db: Session = None):
        self.db = db or SessionLocal()
    
    def detect_brute_force(self, user_id: int, threshold: int = 5, window_seconds: int = 300):
        """Detect brute force attacks - multiple failed logins in short time"""
        cutoff_time = datetime.utcnow() - timedelta(seconds=window_seconds)
        failed_logins = self.db.query(Event).filter(
            Event.user_id == user_id,
            Event.event_type == 'login_failed',
            Event.timestamp >= cutoff_time,
            Event.success == False
        ).count()
        
        if failed_logins >= threshold:
            return {
                'detected': True,
                'alert_type': 'Brute Force Attack',
                'severity': 'Critical',
                'description': f'{failed_logins} failed login attempts in {window_seconds}s',
                'failed_attempts': failed_logins
            }
        return {'detected': False}
    
    def detect_credential_theft(self, user_id: int):
        """Detect credential theft - login from new location/device"""
        recent_events = self.db.query(Event).filter(
            Event.user_id == user_id,
            Event.event_type == 'login_success',
            Event.timestamp >= datetime.utcnow() - timedelta(hours=24)
        ).order_by(Event.timestamp.desc()).all()
        
        if len(recent_events) >= 2:
            last_location = recent_events[0].location
            prev_location = recent_events[1].location
            
            if last_location != prev_location:
                return {
                    'detected': True,
                    'alert_type': 'Credential Theft',
                    'severity': 'Major',
                    'description': f'Login from new location: {last_location} (previous: {prev_location})',
                    'locations': [prev_location, last_location]
                }
        return {'detected': False}
    
    def detect_lateral_movement(self, user_id: int):
        """Detect lateral movement - privilege escalation attempts"""
        recent_events = self.db.query(Event).filter(
            Event.user_id == user_id,
            Event.event_type.in_(['privilege_escalation', 'admin_access_attempt']),
            Event.timestamp >= datetime.utcnow() - timedelta(hours=1)
        ).all()
        
        if len(recent_events) >= 2:
            return {
                'detected': True,
                'alert_type': 'Lateral Movement',
                'severity': 'Critical',
                'description': f'{len(recent_events)} privilege escalation attempts detected',
                'attempts': len(recent_events)
            }
        return {'detected': False}
    
    def detect_unusual_activity(self, user_id: int):
        """Detect unusual activity - off-hours access"""
        recent_event = self.db.query(Event).filter(
            Event.user_id == user_id
        ).order_by(Event.timestamp.desc()).first()
        
        if recent_event:
            hour = recent_event.timestamp.hour
            if hour >= 22 or hour <= 6:
                return {
                    'detected': True,
                    'alert_type': 'Unusual Activity',
                    'severity': 'Minor',
                    'description': f'Off-hours access at {recent_event.timestamp.strftime("%H:%M")}',
                    'hour': hour
                }
        return {'detected': False}
    
    def create_alert(self, user_id: int, alert_data: dict) -> dict:
        """Create an alert in the database"""
        try:
            alert_id = uuid.uuid4()
            detection_time = datetime.utcnow()
            
            alert = Alert(
                id=alert_id,
                user_id=user_id,
                alert_type=alert_data['alert_type'],
                severity=alert_data['severity'],
                title=f"{alert_data['alert_type']} - User {user_id}",
                description=alert_data['description'],
                status='Detected',
                detection_timestamp=detection_time,
                detection_time_ms=0.5
            )
            
            self.db.add(alert)
            self.db.commit()
            self.db.refresh(alert)
            
            return {
                'created': True,
                'alert_id': str(alert_id),
                'message': f"Alert created: {alert_data['alert_type']}"
            }
        except Exception as e:
            self.db.rollback()
            return {'created': False, 'error': str(e)}
    
    def run_all_detections(self, user_id: int) -> list:
        """Run all detections for a user"""
        alerts_created = []
        
        bf_result = self.detect_brute_force(user_id)
        if bf_result['detected']:
            alert = self.create_alert(user_id, bf_result)
            if alert['created']:
                alerts_created.append(alert)
        
        ct_result = self.detect_credential_theft(user_id)
        if ct_result['detected']:
            alert = self.create_alert(user_id, ct_result)
            if alert['created']:
                alerts_created.append(alert)
        
        lm_result = self.detect_lateral_movement(user_id)
        if lm_result['detected']:
            alert = self.create_alert(user_id, lm_result)
            if alert['created']:
                alerts_created.append(alert)
        
        ua_result = self.detect_unusual_activity(user_id)
        if ua_result['detected']:
            alert = self.create_alert(user_id, ua_result)
            if alert['created']:
                alerts_created.append(alert)
        
        return alerts_created

detection_module = DetectionModule()
