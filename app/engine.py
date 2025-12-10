import asyncio
from typing import Dict, Any, Callable, Optional, List

class WorkflowEngine:
    def __init__(self):
        self.nodes: Dict[str, Callable] = {}
        self.edges: Dict[str, str] = {}
        self.entry_point: Optional[str] = None

    def register_node(self, name: str, func: Callable):  # function to add new task to engine
        self.nodes[name] = func

    def set_entry_point(self, name: str):  # starting point of the engine
        self.entry_point = name

    def add_edge(self, from_node: str, to_node: str):  # connects two task 
        self.edges[from_node] = to_node

    async def run(self, initial_state: Dict[str, Any]) -> Dict[str, Any]:  # asynchronus function
        state = initial_state.copy()  # we will create a copy of input data
        current_node_name = self.entry_point  # set pointer to starting task


        while current_node_name:
            
            if current_node_name not in self.nodes:

                break

            node_func = self.nodes[current_node_name]
            
            try:
                if asyncio.iscoroutinefunction(node_func):
                    result = await node_func(state)
                else:
                    result = node_func(state)
            except Exception as e:
     
                break

            next_node = None
            
            if isinstance(result, dict):
                state.update(result)

                next_node = self.edges.get(current_node_name)

            elif isinstance(result, tuple) and len(result) == 2:
                updates, dynamic_next = result

                if isinstance(updates, dict):
                    state.update(updates)

                next_node = dynamic_next
            else:
                if result:
                    pass
                next_node = self.edges.get(current_node_name)

            current_node_name = next_node
            
            if current_node_name == "__END__":
                break

        return {"state": state}

node_registry: Dict[str, Callable] = {}

def register_tool(name: str):
    def decorator(func):
        node_registry[name] = func
        return func
    return decorator
