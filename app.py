from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

load_dotenv()

from routes import alerts, events, investigations, responses, metrics

app = FastAPI(
    title="Identity Threat Detection & Response System",
    description="A modular system for detecting and responding to identity-based threats",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(events.router)
app.include_router(alerts.router)
app.include_router(investigations.router)
app.include_router(responses.router)
app.include_router(metrics.router)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Identity Threat Detection System"}

@app.get("/")
async def root():
    return {"message": "Identity Threat Detection & Response System", "docs": "/docs", "health": "/health"}

@app.post("/api/detect")
async def trigger_detection(user_id: int):
    """Trigger threat detection for a user"""
    from database.db import SessionLocal
    from modules.detection import DetectionModule
    from modules.investigation import InvestigationModule
    from modules.response import ResponseModule
    
    db = SessionLocal()
    
    try:
        detection = DetectionModule(db)
        investigation = InvestigationModule(db)
        response = ResponseModule(db)
        
        alerts_created = detection.run_all_detections(user_id)
        
        results = {
            'user_id': user_id,
            'alerts_created': len(alerts_created),
            'alerts': []
        }
        
        for alert_info in alerts_created:
            alert_id = alert_info['alert_id']
            inv_result = investigation.analyze_alert(alert_id)
            
            if inv_result['created']:
                investigation_id = inv_result['investigation_id']
                resp_result = response.execute_response(alert_id, investigation_id)
                
                results['alerts'].append({
                    'alert_id': alert_id,
                    'investigation_id': investigation_id,
                    'risk_score': inv_result.get('risk_score'),
                    'actions_executed': resp_result.get('count')
                })
        
        return results
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("API_PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)


@app.post("/api/simulate")
async def simulate_threat(threat_type: str = "brute_force", user_id: int = 1):
    from database.db import SessionLocal
    from models.event import Event
    from models.user import User
    from modules.detection import DetectionModule
    from modules.investigation import InvestigationModule
    from modules.response import ResponseModule
    from datetime import datetime, timedelta
    import random
    
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            user = User(id=user_id, username=f'user_{user_id}', email=f'user{user_id}@company.com')
            db.add(user)
            db.commit()
        
        locations = ['New York', 'London', 'Tokyo']
        ips = ['192.168.1.100', '10.0.0.50', '172.16.0.1']
        now = datetime.utcnow()
        
        if threat_type == 'brute_force':
            for i in range(6):
                event = Event(user_id=user_id, event_type='login_failed', timestamp=now - timedelta(minutes=2-i), source_ip=random.choice(ips), location=random.choice(locations), success=False)
                db.add(event)
        
        db.commit()
        detection = DetectionModule(db)
        investigation = InvestigationModule(db)
        response = ResponseModule(db)
        alerts = detection.run_all_detections(user_id)
        results = {'threat_type': threat_type, 'user_id': user_id, 'alerts_created': len(alerts), 'alerts': []}
        for alert_info in alerts:
            alert_id = alert_info['alert_id']
            inv_result = investigation.analyze_alert(alert_id)
            if inv_result['created']:
                investigation_id = inv_result['investigation_id']
                resp_result = response.execute_response(alert_id, investigation_id)
                results['alerts'].append({'alert_id': alert_id, 'investigation_id': investigation_id, 'risk_score': inv_result.get('risk_score'), 'actions': resp_result.get('count')})
        return results
    except Exception as e:
        return {'error': str(e)}
    finally:
        db.close()
@app.post("/api/simulate-sql")
async def simulate_threat_sql(threat_type: str = "brute_force", user_id: int = 1):
    """Simulate a threat using direct SQL"""
    from database.db import SessionLocal
    from datetime import datetime, timedelta
    import random
    from sqlalchemy import text
    
    db = SessionLocal()
    try:
        locations = ['New York', 'London', 'Tokyo']
        ips = ['192.168.1.100', '10.0.0.50', '172.16.0.1']
        now = datetime.utcnow()
        
        if threat_type == 'brute_force':
            for i in range(6):
                timestamp = now - timedelta(minutes=2-i)
                sql = text("""
                    INSERT INTO events (user_id, event_type, timestamp, source_ip, location, success)
                    VALUES (:user_id, :event_type, :timestamp, :source_ip, :location, :success)
                """)
                db.execute(sql, {
                    'user_id': user_id,
                    'event_type': 'login_failed',
                    'timestamp': timestamp,
                    'source_ip': random.choice(ips),
                    'location': random.choice(locations),
                    'success': False
                })
        
        db.commit()
        
        # Now run detection
        from modules.detection import DetectionModule
        from modules.investigation import InvestigationModule
        from modules.response import ResponseModule
        
        detection = DetectionModule(db)
        investigation = InvestigationModule(db)
        response = ResponseModule(db)
        
        alerts = detection.run_all_detections(user_id)
        
        results = {
            'threat_type': threat_type,
            'user_id': user_id,
            'alerts_created': len(alerts),
            'alerts': []
        }
        
        for alert_info in alerts:
            alert_id = alert_info.get('alert_id')
            if alert_id:
                inv_result = investigation.analyze_alert(alert_id)
                if inv_result.get('created'):
                    investigation_id = inv_result.get('investigation_id')
                    resp_result = response.execute_response(alert_id, investigation_id)
                    results['alerts'].append({
                        'alert_id': alert_id,
                        'investigation_id': investigation_id,
                        'risk_score': inv_result.get('risk_score'),
                        'actions': resp_result.get('count')
                    })
        
        return results
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {'error': str(e), 'traceback': traceback.format_exc()}
    finally:
        db.close()
