from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# --- Provider ---
class ProviderBase(BaseModel):
    name: str
    base_url: str
    api_key: str

class ProviderCreate(ProviderBase):
    pass

class ProviderResponse(ProviderBase):
    id: str

    class Config:
        from_attributes = True

# --- LlmModel ---
class LlmModelBase(BaseModel):
    name: str
    provider_id: str
    provider_model_name: str

class LlmModelCreate(LlmModelBase):
    pass

class LlmModelResponse(LlmModelBase):
    id: str

    class Config:
        from_attributes = True

# --- Project ---
class ProjectBase(BaseModel):
    name: str

class ProjectCreate(ProjectBase):
    pass

class ProjectResponse(ProjectBase):
    id: str
    api_key: str

    class Config:
        from_attributes = True

# --- RoutingPolicy ---
class RoutingPolicyBase(BaseModel):
    project_id: str
    requested_model: str
    min_input_length: int = 0
    max_input_length: Optional[int] = None
    target_model_id: str
    fallback_model_id: Optional[str] = None

class RoutingPolicyCreate(RoutingPolicyBase):
    pass

class RoutingPolicyResponse(RoutingPolicyBase):
    id: str

    class Config:
        from_attributes = True

# --- RequestLog ---
class RequestLogBase(BaseModel):
    trace_id: str
    project_id: str
    requested_model: str
    routed_model_id: Optional[str] = None
    provider_id: Optional[str] = None
    status_code: int
    latency_ms: float
    cost: float = 0.0
    is_fallback: bool = False
    routing_reason: Optional[str] = None
    error_message: Optional[str] = None

class RequestLogCreate(RequestLogBase):
    pass

class RequestLogResponse(RequestLogBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True
