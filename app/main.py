import uuid
from fastapi import FastAPI, HTTPException
from typing import Dict, Any
from app.models import GraphCreateRequest, GraphRunRequest, GraphStateResponse
from app.engine import WorkflowEngine, node_registry
import app.workflows.code_review

app = FastAPI(title="Workflow Engine")

graphs: Dict[str, WorkflowEngine] = {}
runs: Dict[str, Dict[str, Any]] = {}

@app.post("/graph/create")
async def create_graph(request: GraphCreateRequest):
    graph_id = str(uuid.uuid4())
    engine = WorkflowEngine()
    
    for node_name in request.nodes:
        if node_name not in node_registry:
            raise HTTPException(status_code=400)
        engine.register_node(node_name, node_registry[node_name])
    
    for from_node, to_node in request.edges.items():
        engine.add_edge(from_node, to_node)
        
    engine.set_entry_point(request.entry_point)
    
    graphs[graph_id] = engine
    return {"graph_id": graph_id}

@app.post("/graph/run")
async def run_graph(request: GraphRunRequest):
    if request.graph_id not in graphs:
        raise HTTPException(status_code=404)
    
    run_id = str(uuid.uuid4())
    engine = graphs[request.graph_id]
    
    runs[run_id] = {
        "status": "running",
        "state": request.initial_state,
        "logs": []
    }
    
    try:
        result = await engine.run(request.initial_state)
        runs[run_id]["state"] = result["state"]
        runs[run_id]["logs"] = result["logs"]
        runs[run_id]["status"] = "completed"
    except Exception as e:
        runs[run_id]["status"] = "failed"
        runs[run_id]["error"] = str(e)
        
    return {
        "run_id": run_id,
        "final_state": runs[run_id]["state"],
        "logs": runs[run_id]["logs"]
    }

@app.get("/graph/state/{run_id}")
async def get_run_state(run_id: str):
    if run_id not in runs:
        raise HTTPException(status_code=404)
    
    run_data = runs[run_id]
    return GraphStateResponse(
        run_id=run_id,
        status=run_data["status"],
        state=run_data.get("state", {}),
        logs=run_data.get("logs", [])
    )

@app.get("/tools")
async def list_tools():
    return {"tools": list(node_registry.keys())}
