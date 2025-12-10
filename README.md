# Agent Workflow Engine

A simple, lightweight backend engine for defining and executing agent workflows, built with Python and FastAPI.

## Features

- **Graph-based Execution**: Define workflows as nodes (functions) and edges.
- **State Management**: Shared state flows between nodes.
- **Dynamic Routing**: Nodes can determine the next step dynamically (branching/looping).
- **Tool Registry**: Simple decorator-based registration for workflow steps.
- **FastAPI Interface**: Create and run graphs via REST APIs.

## Setup & Running

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://127.0.0.1:8000`.
Interactive docs are at `http://127.0.0.1:8000/docs`.

## Usage Example: Code Review Agent

This project includes a sample "Code Review" workflow.

### 1. Create the Graph
POST `/graph/create`
```json
{
  "nodes": [
    "extract_functions",
    "check_complexity",
    "detect_issues",
    "suggest_improvements",
    "quality_gate"
  ],
  "edges": {
    "extract_functions": "check_complexity",
    "check_complexity": "detect_issues",
    "detect_issues": "quality_gate",
    "suggest_improvements": "quality_gate"
  },
  "entry_point": "extract_functions"
}
```
*Note: The `quality_gate` node handles the looping logic internally by returning the name of the next node ("suggest_improvements" or "__END__").*

### 2. Run the Graph
POST `/graph/run`
```json
{
  "graph_id": "<YOUR_GRAPH_ID>",
  "initial_state": {
    "code": "def hello():\n    print('world')\n    try:\n        x = 1\n    except:\n        pass",
    "threshold": 90
  }
}
```

### 3. Check Status
GET `/graph/state/{run_id}`

## Future Improvements

- **Persistence**: Store graphs and run history in a database (Postgres/SQLite).
- **Async Background Tasks**: Use Celery or ARQ for long-running workflows so the API doesn't block.
- **WebSockets**: Stream logs and state updates in real-time to the client.
- **Visual Editor**: A frontend to drag-and-drop nodes.
- **Better Error Handling**: More granular error states and retry mechanisms.
