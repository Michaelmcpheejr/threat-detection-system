from datetime import datetime
import uuid
import json
from sqlalchemy.orm import Session
from models.response import Response
from models.alert import Alert
from models.investigation import Investigation
from database.db import SessionLocal

class ResponseModule:
    """Executes automated responses to threats"""
    
    def __init__(self, db: Session = None):
        self.db = db or SessionLocal()
    
    def execute_response(self, alert_id: str, investigation_id: str) -> dict:
        """Execute response based on alert severity"""
        alert = self.db.query(Alert).filter(Alert.id == alert_id).first()
        investigation = self.db.query(Investigation).filter(Investigation.id == investigation_id).first()
        
        if not alert or not investigation:
            return {'executed': False, 'error': 'Alert or investigation not found'}
        
        actions = []
        
        if alert.severity == 'Critical':
            actions = ['reset_password', 'revoke_sessions', 'escalate_immediately']
        elif alert.severity == 'Major':
            actions = ['reset_password', 'escalate_for_review']
        else:
            actions = ['log_event', 'flag_for_review']
        
        executed_actions = []
        
        for action in actions:
            result = self.execute_action(action, alert.user_id, alert_id, investigation_id)
            executed_actions.append(result)
        
        return {
            'executed': True,
            'actions': executed_actions,
            'count': len(executed_actions)
        }
    
    def execute_action(self, action_type: str, user_id: int, alert_id: str, investigation_id: str) -> dict:
        """Execute a specific response action"""
        try:
            response_id = uuid.uuid4()
            
            action_descriptions = {
                'reset_password': f'Reset password for user {user_id}',
                'revoke_sessions': f'Revoke all active sessions for user {user_id}',
                'escalate_immediately': f'Escalate to security team immediately',
                'log_event': f'Log event for user {user_id}',
                'escalate_for_review': f'Escalate to security team for review'
            }
            
            response = Response(
                id=response_id,
                alert_id=alert_id,
                investigation_id=investigation_id,
                action_type=action_type,
                action_description=action_descriptions.get(action_type, action_type),
                action_status='Executed',
                executed_by='System',
                result=json.dumps({'status': 'success', 'action': action_type}),
                executed_at=datetime.utcnow()
            )
            
            self.db.add(response)
            self.db.commit()
            
            return {
                'action': action_type,
                'status': 'Executed',
                'response_id': str(response_id)
            }
        except Exception as e:
            self.db.rollback()
            return {
                'action': action_type,
                'status': 'Failed',
                'error': str(e)
            }

response_module = ResponseModule()
