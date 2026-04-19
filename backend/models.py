import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from database import Base

def generate_uuid():
    return str(uuid.uuid4())

class Provider(Base):
    __tablename__ = "providers"

    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, unique=True, index=True, nullable=False)
    base_url = Column(String, nullable=False)
    api_key = Column(String, nullable=False)

    models = relationship("LlmModel", back_populates="provider")
    request_logs = relationship("RequestLog", back_populates="provider")

class LlmModel(Base):
    __tablename__ = "llm_models"

    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, index=True, nullable=False) # Internal name
    provider_id = Column(String, ForeignKey("providers.id"), nullable=False)
    provider_model_name = Column(String, nullable=False) # Name used by provider API

    provider = relationship("Provider", back_populates="models")
    routing_targets = relationship("RoutingPolicy", foreign_keys="RoutingPolicy.target_model_id", back_populates="target_model")
    routing_fallbacks = relationship("RoutingPolicy", foreign_keys="RoutingPolicy.fallback_model_id", back_populates="fallback_model")
    request_logs = relationship("RequestLog", back_populates="routed_model")

class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, unique=True, index=True, nullable=False)
    api_key = Column(String, unique=True, index=True, nullable=False, default=generate_uuid) # For Bearer token auth

    routing_policies = relationship("RoutingPolicy", back_populates="project")
    request_logs = relationship("RequestLog", back_populates="project")

class RoutingPolicy(Base):
    __tablename__ = "routing_policies"

    id = Column(String, primary_key=True, default=generate_uuid)
    project_id = Column(String, ForeignKey("projects.id"), nullable=False)
    requested_model = Column(String, index=True, nullable=False) # The model requested in API, e.g., 'gpt-3.5-turbo' or 'auto'
    min_input_length = Column(Integer, default=0) # Rule condition
    max_input_length = Column(Integer, nullable=True) # Rule condition
    target_model_id = Column(String, ForeignKey("llm_models.id"), nullable=False)
    fallback_model_id = Column(String, ForeignKey("llm_models.id"), nullable=True)

    project = relationship("Project", back_populates="routing_policies")
    target_model = relationship("LlmModel", foreign_keys=[target_model_id], back_populates="routing_targets")
    fallback_model = relationship("LlmModel", foreign_keys=[fallback_model_id], back_populates="routing_fallbacks")

class RequestLog(Base):
    __tablename__ = "request_logs"

    id = Column(String, primary_key=True, default=generate_uuid)
    trace_id = Column(String, index=True, nullable=False)
    project_id = Column(String, ForeignKey("projects.id"), nullable=False)
    requested_model = Column(String, nullable=False)
    routed_model_id = Column(String, ForeignKey("llm_models.id"), nullable=True)
    provider_id = Column(String, ForeignKey("providers.id"), nullable=True)
    
    status_code = Column(Integer, nullable=False)
    latency_ms = Column(Float, nullable=False)
    cost = Column(Float, default=0.0)
    is_fallback = Column(Boolean, default=False)
    routing_reason = Column(String, nullable=True)
    error_message = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="request_logs")
    routed_model = relationship("LlmModel", back_populates="request_logs")
    provider = relationship("Provider", back_populates="request_logs")
