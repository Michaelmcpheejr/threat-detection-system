from sqlalchemy import Column, String, DateTime, Text, ForeignKey
from sqlalchemy.types import UUID as SQLUUID
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class Response(Base):
    __tablename__ = "responses"

    id = Column(SQLUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    alert_id = Column(SQLUUID(as_uuid=True), ForeignKey("alerts.id"), nullable=False)
    investigation_id = Column(SQLUUID(as_uuid=True), ForeignKey("investigations.id"))
    action_type = Column(String(100), nullable=False)
    action_description = Column(Text)
    action_status = Column(String(50), default='Pending')
    executed_by = Column(String(255))
    result = Column(String, nullable=True)
    executed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': str(self.id),
            'alert_id': str(self.alert_id),
            'investigation_id': str(self.investigation_id) if self.investigation_id else None,
            'action_type': self.action_type,
            'action_description': self.action_description,
            'action_status': self.action_status,
            'executed_by': self.executed_by,
            'result': self.result,
            'executed_at': self.executed_at.isoformat() if self.executed_at else None,
            'created_at': self.created_at.isoformat(),
        }
