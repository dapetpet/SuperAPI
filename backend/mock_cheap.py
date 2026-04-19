from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn
import asyncio

app = FastAPI()

@app.post("/v1/chat/completions")
async def cheap_completions(request: Request):
    payload = await request.json()
    model = payload.get("model")
    return JSONResponse({
        "id": "chatcmpl-123",
        "object": "chat.completion",
        "created": 1677652288,
        "model": model,
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": f"Response from CHEAP provider (model: {model})"
            },
            "finish_reason": "stop"
        }],
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 10,
            "total_tokens": 20
        }
    })

if __name__ == "__main__":
    import sys
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8001
    uvicorn.run(app, host="0.0.0.0", port=port)
