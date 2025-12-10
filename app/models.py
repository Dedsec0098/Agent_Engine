from typing import Dict, List, Any, Optional
from pydantic import BaseModel

class GraphCreateRequest(BaseModel):
    nodes: List[str]
    edges: Dict[str, str]
    entry_point: str

class GraphRunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]

class GraphStateResponse(BaseModel):
    run_id: str
    status: str
    state: Dict[str, Any]
    logs: List[str]
