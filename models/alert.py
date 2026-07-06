from sqlalchemy import Column, Integer, String, DateTime, Text, Float, ForeignKey
from sqlalchemy.types import UUID as SQLUUID
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(SQLUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    rule_id = Column(Integer, ForeignKey("detection_rules.id"))
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    triggering_event_id = Column(Integer, ForeignKey("events.id"))
    alert_type = Column(String(255), nullable=False)
    severity = Column(String(50), nullable=False)
    title = Column(String(500))
    description = Column(Text)
    status = Column(String(50), default='Detected')
    detection_timestamp = Column(DateTime, nullable=False)
    detection_time_ms = Column(Float)
    response_time_ms = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': str(self.id),
            'rule_id': self.rule_id,
            'user_id': self.user_id,
            'alert_type': self.alert_type,
            'severity': self.severity,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'detection_timestamp': self.detection_timestamp.isoformat(),
            'detection_time_ms': self.detection_time_ms,
            'response_time_ms': self.response_time_ms,
            'created_at': self.created_at.isoformat(),
        }
