from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_type = Column(String(255), nullable=False)
    timestamp = Column(DateTime, nullable=False)
    source_ip = Column(String(45))
    location = Column(String(255))
    device_name = Column(String(255))
    resource_accessed = Column(String(255))
    success = Column(Boolean)
    session_id = Column(String(36))
    additional_data = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'event_type': self.event_type,
            'timestamp': self.timestamp.isoformat(),
            'source_ip': self.source_ip,
            'location': self.location,
            'device_name': self.device_name,
            'resource_accessed': self.resource_accessed,
            'success': self.success,
            'session_id': self.session_id,
            'additional_data': self.additional_data,
        }
