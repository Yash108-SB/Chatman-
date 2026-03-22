from dataclasses import dataclass
from shared.configuration import BaseConfiguration

@dataclass
class AgentConfiguration(BaseConfiguration):
    """Configuration for retrieval graph."""
    router_model: str = "openrouter/qwen/qwen3-vl-235b-a22b-thinking"
