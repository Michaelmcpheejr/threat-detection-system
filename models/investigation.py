from sqlalchemy import Column, String, DateTime, Text, Float, ForeignKey, ARRAY, Integer
from sqlalchemy.types import UUID as SQLUUID
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class Investigation(Base):
    __tablename__ = "investigations"

    id = Column(SQLUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    alert_id = Column(SQLUUID(as_uuid=True), ForeignKey("alerts.id"), unique=True, nullable=False)
    investigator = Column(String(255))
    status = Column(String(50), default='In Progress')
    timeline = Column(String, nullable=True)
    correlated_events = Column(ARRAY(Integer))
    findings = Column(Text)
    risk_score = Column(Float)
    severity_updated = Column(String(50))
    conclusion = Column(Text)
    started_at = Column(DateTime, nullable=False)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': str(self.id),
            'alert_id': str(self.alert_id),
            'investigator': self.investigator,
            'status': self.status,
            'timeline': self.timeline,
            'correlated_events': self.correlated_events,
            'findings': self.findings,
            'risk_score': self.risk_score,
            'severity_updated': self.severity_updated,
            'conclusion': self.conclusion,
            'started_at': self.started_at.isoformat() if self.started_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
        }
