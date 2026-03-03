from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
import datetime

class ContextBlock(BaseModel):
    key: str
    value: Any
    source_step: int
    timestamp: str = Field(default_factory=lambda: datetime.datetime.now().isoformat())
    importance: float = 1.0  # 0 to 1

class InteractionLog(BaseModel):
    step: int
    input: str
    tool_used: Optional[str]
    tool_output: Optional[str]
    agent_response: str
    active_context: List[ContextBlock]

class ContinuityTracker:
    def __init__(self):
        self.history: List[InteractionLog] = []
        self.persistent_context: Dict[str, ContextBlock] = {}
        self.step_counter = 0

    def log_interaction(self, input_text: str, tool: Optional[str], output: Optional[str], response: str):
        self.step_counter += 1
        log = InteractionLog(
            step=self.step_counter,
            input=input_text,
            tool_used=tool,
            tool_output=output,
            agent_response=response,
            active_context=list(self.persistent_context.values())
        )
        self.history.append(log)

    def extract_context(self, response_text: str):
        """
        In a real scenario, this would use an LLM to extract key facts.
        For this prototype, we'll use a simple heuristic or simulated extraction.
        """
        # Simulated extraction of 'vegan' constraint if mentioned
        if "vegan" in response_text.lower() or "dietary" in response_text.lower():
            self.update_context("dietary_restriction", "Vegan", 0.9)
        
        if "budget" in response_text.lower():
            self.update_context("budget_constraint", "Low", 0.7)

    def update_context(self, key: str, value: Any, importance: float):
        self.persistent_context[key] = ContextBlock(
            key=key,
            value=value,
            source_step=self.step_counter,
            importance=importance
        )

    def get_context_summary(self) -> str:
        if not self.persistent_context:
            return "No persistent context active."
        summary = "CRITICAL PERSISTENT CONTEXT:\n"
        for key, block in self.persistent_context.items():
            summary += f"- {key}: {block.value} (from step {block.source_step})\n"
        return summary

    def calculate_continuity_score(self) -> float:
        """Simple metric: % of critical facts preserved vs lost."""
        if not self.persistent_context: return 1.0
        # Simulated score calculation
        return 0.95 # High continuity
