import datetime
from enum import Enum
from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field
import uuid

class BlockStatus(str, Enum):
    ACTIVE = "active"
    SUMMARIZED = "summarized"
    DROPPED = "dropped"

class MemoryBlock(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    text: str
    tokens: int
    importance: float = 0.5  # 0 to 1
    recency: float = 1.0     # 0 to 1
    relevance: float = 0.0   # 0 to 1
    priority_score: float = 0.0
    status: BlockStatus = BlockStatus.ACTIVE
    summary: Optional[str] = None
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.now)

class MemoryManager:
    def __init__(self, token_limit: int = 2000):
        self.blocks: List[MemoryBlock] = []
        self.token_limit = token_limit
        self.total_tokens = 0
        self.current_step = 0

    def add_block(self, text: str, tokens: int, importance: float = 0.5):
        block = MemoryBlock(text=text, tokens=tokens, importance=importance)
        self.blocks.append(block)
        self.recalculate_scores()
        self.manage_budget()
        return block

    def recalculate_scores(self, query: Optional[str] = None):
        for i, block in enumerate(self.blocks):
            # Recency: Linear decay from end of memory
            recency = (i + 1) / len(self.blocks)
            block.recency = recency

            # Relevance: Simulated simple keyword match if query exists
            if query:
                common_words = set(query.lower().split()) & set(block.text.lower().split())
                block.relevance = min(1.0, len(common_words) * 0.2)
            else:
                block.relevance = 0.5

            # Priority Score Calculation
            # 40% Importance, 40% Recency, 20% Relevance
            block.priority_score = (block.importance * 0.4) + (block.recency * 0.4) + (block.relevance * 0.2)

    def manage_budget(self):
        # Sort blocks by priority_score descending
        sorted_active = sorted([b for b in self.blocks if b.status != BlockStatus.DROPPED], 
                               key=lambda x: x.priority_score, reverse=True)
        
        current_tokens = 0
        for block in sorted_active:
            if block.status == BlockStatus.DROPPED:
                continue
                
            if current_tokens + block.tokens <= self.token_limit:
                block.status = BlockStatus.ACTIVE
                current_tokens += block.tokens
            elif current_tokens + (block.tokens // 3) <= self.token_limit:
                # Summarize if it fits partially
                block.status = BlockStatus.SUMMARIZED
                if not block.summary:
                    block.summary = f"Summary of: {block.text[:30]}..."
                current_tokens += (block.tokens // 3)
            else:
                block.status = BlockStatus.DROPPED
        
        self.total_tokens = current_tokens

    def get_serialization(self):
        return [b.dict() for b in self.blocks]

if __name__ == "__main__":
    mgr = MemoryManager(token_limit=100)
    mgr.add_block("I am a vegan traveler looking for budget flights to Paris.", 40, importance=0.9)
    mgr.add_block("Flight search returned results for Paris.", 30, importance=0.5)
    mgr.add_block("User requested hotel booking in Paris.", 35, importance=0.7)
    mgr.add_block("Reminder: I need a desk in the hotel.", 20, importance=0.6)
    
    for b in mgr.blocks:
        print(f"[{b.status}] Score: {b.priority_score:.2f} | {b.text[:40]}")
    print(f"Total tokens used: {mgr.total_tokens}")
