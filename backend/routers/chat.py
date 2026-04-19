import uuid
import time
import json
from typing import Dict, Any
import httpx
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import StreamingResponse, JSONResponse
from sqlalchemy.orm import Session

from database import get_db, SessionLocal
import models

router = APIRouter()
security = HTTPBearer()

def get_current_project(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    api_key = credentials.credentials
    project = db.query(models.Project).filter(models.Project.api_key == api_key).first()
    if not project:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return project

def log_request(db: Session, trace_id: str, project_id: str, requested_model: str, 
                routed_model_id: str = None, provider_id: str = None,
                status_code: int = 500, latency_ms: float = 0.0, 
                error_message: str = None, cost: float = 0.0,
                is_fallback: bool = False, routing_reason: str = None):
    log_entry = models.RequestLog(
        trace_id=trace_id,
        project_id=project_id,
        requested_model=requested_model,
        routed_model_id=routed_model_id,
        provider_id=provider_id,
        status_code=status_code,
        latency_ms=latency_ms,
        cost=cost,
        error_message=error_message,
        is_fallback=is_fallback,
        routing_reason=routing_reason
    )
    db.add(log_entry)
    db.commit()

async def stream_generator(url: str, headers: dict, payload: dict, trace_id: str, project_id: str, requested_model: str, llm_model_id: str, provider_id: str, start_time: float):
    async with httpx.AsyncClient() as client:
        req = client.build_request("POST", url, headers=headers, json=payload)
        response = await client.send(req, stream=True)
        if response.status_code >= 400:
            error_text = await response.aread()
            with SessionLocal() as db:
                latency = (time.time() - start_time) * 1000
                log_request(db, trace_id, project_id, requested_model, llm_model_id, provider_id, response.status_code, latency, str(error_text))
            yield json.dumps({"error": "Provider error", "details": str(error_text)})
            return

        try:
            async for chunk in response.aiter_bytes():
                yield chunk
        except Exception as e:
            with SessionLocal() as db:
                latency = (time.time() - start_time) * 1000
                log_request(db, trace_id, project_id, requested_model, llm_model_id, provider_id, 500, latency, str(e))
            raise
        finally:
            latency = (time.time() - start_time) * 1000
            with SessionLocal() as db:
                log_request(db, trace_id, project_id, requested_model, llm_model_id, provider_id, 200, latency)

async def handle_completion(
    request: Request,
    payload: Dict[Any, Any],
    project: models.Project,
    db: Session
):
    trace_id = str(uuid.uuid4())
    start_time = time.time()
    requested_model_name = payload.get("model", "")
    stream = payload.get("stream", False)

    # 1. Routing
    input_length = sum(len(m.get("content", "")) for m in payload.get("messages", []))
    
    policies = db.query(models.RoutingPolicy).filter(
        models.RoutingPolicy.project_id == project.id,
        models.RoutingPolicy.requested_model == requested_model_name
    ).all()

    policy = None
    for p in policies:
        min_len = p.min_input_length or 0
        max_len = p.max_input_length or float('inf')
        if min_len <= input_length <= max_len:
            policy = p
            break

    target_model = None
    fallback_model = None

    if policy:
        target_model = db.query(models.LlmModel).filter(models.LlmModel.id == policy.target_model_id).first()
        if policy.fallback_model_id:
            fallback_model = db.query(models.LlmModel).filter(models.LlmModel.id == policy.fallback_model_id).first()
    else:
        target_model = db.query(models.LlmModel).filter(models.LlmModel.name == requested_model_name).first()

    if not target_model:
        latency = (time.time() - start_time) * 1000
        log_request(db, trace_id, project.id, requested_model_name, status_code=404, latency_ms=latency, error_message="Model not found")
        raise HTTPException(status_code=404, detail=f"Model '{requested_model_name}' not found or routed")

    models_to_try = [target_model]
    if fallback_model:
        models_to_try.append(fallback_model)

    # 2. Forwarding
    for attempt, llm_model in enumerate(models_to_try):
        is_fallback = attempt > 0
        provider = db.query(models.Provider).filter(models.Provider.id == llm_model.provider_id).first()
        if not provider:
            continue
        
        url = f"{provider.base_url.rstrip('/')}/chat/completions" # OpenAI compatibility path
        headers = {
            "Authorization": f"Bearer {provider.api_key}",
            "Content-Type": "application/json"
        }
        
        forward_payload = payload.copy()
        forward_payload["model"] = llm_model.provider_model_name

        try:
            if stream:
                return StreamingResponse(
                    stream_generator(url, headers, forward_payload, trace_id, project.id, requested_model_name, llm_model.id, provider.id, start_time), 
                    media_type="text/event-stream"
                )
            else:
                async with httpx.AsyncClient() as client:
                    response = await client.post(url, headers=headers, json=forward_payload)
                    
                    if response.status_code >= 400:
                        latency = (time.time() - start_time) * 1000
                        log_request(db, trace_id, project.id, requested_model_name, llm_model.id, provider.id, response.status_code, latency, response.text, is_fallback=is_fallback, routing_reason="failed_attempt")
                        if attempt < len(models_to_try) - 1:
                            continue
                        else:
                            return JSONResponse(status_code=response.status_code, content=response.json() if "application/json" in response.headers.get("content-type", "") else {"error": response.text})
                    
                    data = response.json()
                    latency = (time.time() - start_time) * 1000
                    # Here we could calculate cost based on prompt_tokens and completion_tokens if we had pricing info
                    log_request(db, trace_id, project.id, requested_model_name, llm_model.id, provider.id, 200, latency, is_fallback=is_fallback, routing_reason="success")
                    return JSONResponse(content=data)

        except Exception as e:
            latency = (time.time() - start_time) * 1000
            log_request(db, trace_id, project.id, requested_model_name, llm_model.id, provider.id, 500, latency, str(e), is_fallback=is_fallback, routing_reason="exception")
            if attempt < len(models_to_try) - 1:
                continue
            raise HTTPException(status_code=500, detail="Internal Server Error during forwarding")

    latency = (time.time() - start_time) * 1000
    log_request(db, trace_id, project.id, requested_model_name, status_code=500, latency_ms=latency, error_message="All routing attempts failed")
    raise HTTPException(status_code=500, detail="All routing attempts failed")

@router.post("/chat/completions")
async def chat_completions(
    request: Request,
    project: models.Project = Depends(get_current_project),
    db: Session = Depends(get_db)
):
    try:
        payload = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON body")
    
    return await handle_completion(request, payload, project, db)
