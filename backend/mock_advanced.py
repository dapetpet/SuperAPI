from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn
import asyncio

app = FastAPI()

# Simulate failure for testing fallback!
fail_count = 0

@app.post("/v1/chat/completions")
async def advanced_completions(request: Request):
    global fail_count
    fail_count += 1
    
    if fail_count <= 2:
        # Simulate 500 error on first 2 requests
        return JSONResponse({"error": "Internal Server Error from Advanced Provider"}, status_code=500)

    payload = await request.json()
    model = payload.get("model")
    return JSONResponse({
        "id": "chatcmpl-456",
        "object": "chat.completion",
        "created": 1677652288,
        "model": model,
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": f"Response from ADVANCED provider (model: {model})"
            },
            "finish_reason": "stop"
        }],
        "usage": {
            "prompt_tokens": 100,
            "completion_tokens": 50,
            "total_tokens": 150
        }
    })

if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8002
    uvicorn.run(app, host="0.0.0.0", port=port)
