from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from memory_engine import MemoryManager, BlockStatus
from pydantic import BaseModel
from typing import List, Optional

from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

app = FastAPI()

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory = MemoryManager(token_limit=100) # Simulating small budget for demo visibility

class BlockInput(BaseModel):
    text: str
    tokens: int
    importance: float = 0.5

@app.get("/api/memory")
def get_memory():
    return {
        "blocks": memory.get_serialization(), 
        "total_tokens": memory.total_tokens,
        "limit": memory.token_limit
    }

@app.post("/api/add")
def add_block(data: BlockInput):
    memory.add_block(data.text, data.tokens, data.importance)
    return get_memory()

@app.post("/api/clear")
def clear_memory():
    memory.blocks = []
    memory.total_tokens = 0
    return get_memory()

@app.post("/api/recalculate")
def recalculate(query: Optional[str] = None):
    memory.recalculate_scores(query=query)
    memory.manage_budget()
    return get_memory()

# Serve static files from React build
if os.path.exists("frontend/dist"):
    app.mount("/", StaticFiles(directory="frontend/dist", html=True), name="static")
else:
    @app.get("/")
    def read_root():
        return {"status": "Context Memory Prioritization Engine Online (Development Mode - Frontend not built)"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
