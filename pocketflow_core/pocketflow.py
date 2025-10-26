"""
PocketFlow Core - Main workflow engine
"""

from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from enum import Enum
import json


class NodeType(Enum):
    """Types of nodes in a workflow"""
    INPUT = "input"
    PROCESS = "process"
    OUTPUT = "output"
    CONDITION = "condition"
    LOOP = "loop"


class ExecutionStatus(Enum):
    """Status of workflow execution"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"


@dataclass
class NodeConfig:
    """Configuration for a workflow node"""
    id: str
    name: str
    type: NodeType
    config: Dict[str, Any] = field(default_factory=dict)
    inputs: List[str] = field(default_factory=list)
    outputs: List[str] = field(default_factory=list)


@dataclass
class ExecutionContext:
    """Context for workflow execution"""
    workflow_id: str
    execution_id: str
    variables: Dict[str, Any] = field(default_factory=dict)
    status: ExecutionStatus = ExecutionStatus.PENDING
    results: Dict[str, Any] = field(default_factory=dict)
    errors: List[str] = field(default_factory=list)


class Node:
    """Base class for workflow nodes"""
    
    def __init__(self, config: NodeConfig):
        self.config = config
        self.handlers: Dict[str, Callable] = {}
    
    def register_handler(self, event: str, handler: Callable) -> None:
        """Register an event handler"""
        self.handlers[event] = handler
    
    async def execute(self, context: ExecutionContext, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the node"""
        raise NotImplementedError("Subclasses must implement execute()")
    
    def validate_inputs(self, inputs: Dict[str, Any]) -> bool:
        """Validate node inputs"""
        for input_name in self.config.inputs:
            if input_name not in inputs:
                return False
        return True


class Workflow:
    """Main workflow class"""
    
    def __init__(self, workflow_id: str, name: str):
        self.workflow_id = workflow_id
        self.name = name
        self.nodes: Dict[str, Node] = {}
        self.connections: List[tuple] = []
        self.context: Optional[ExecutionContext] = None
    
    def add_node(self, node: Node) -> None:
        """Add a node to the workflow"""
        self.nodes[node.config.id] = node
    
    def connect_nodes(self, source_id: str, target_id: str, 
                     source_output: str = None, target_input: str = None) -> None:
        """Connect two nodes"""
        self.connections.append({
            'source': source_id,
            'target': target_id,
            'source_output': source_output,
            'target_input': target_input
        })
    
    def get_node(self, node_id: str) -> Optional[Node]:
        """Get a node by ID"""
        return self.nodes.get(node_id)
    
    def get_execution_order(self) -> List[str]:
        """Get the execution order of nodes (topological sort)"""
        # Simple topological sort implementation
        visited = set()
        order = []
        
        def visit(node_id: str):
            if node_id in visited:
                return
            visited.add(node_id)
            
            # Find all nodes that depend on this one
            for conn in self.connections:
                if conn['source'] == node_id:
                    visit(conn['target'])
            
            order.append(node_id)
        
        for node_id in self.nodes:
            visit(node_id)
        
        return order
    
    async def execute(self, variables: Dict[str, Any] = None) -> ExecutionContext:
        """Execute the workflow"""
        import uuid
        
        execution_id = str(uuid.uuid4())
        self.context = ExecutionContext(
            workflow_id=self.workflow_id,
            execution_id=execution_id,
            variables=variables or {}
        )
        
        self.context.status = ExecutionStatus.RUNNING
        
        try:
            execution_order = self.get_execution_order()
            
            for node_id in execution_order:
                node = self.get_node(node_id)
                if not node:
                    continue
                
                # Gather inputs from previous nodes
                inputs = {}
                for conn in self.connections:
                    if conn['target'] == node_id:
                        source_node = self.get_node(conn['source'])
                        if source_node and conn['source'] in self.context.results:
                            source_output = conn['source_output'] or 'output'
                            target_input = conn['target_input'] or 'input'
                            result = self.context.results[conn['source']]
                            if isinstance(result, dict) and source_output in result:
                                inputs[target_input] = result[source_output]
                
                # Execute node
                result = await node.execute(self.context, inputs)
                self.context.results[node_id] = result
            
            self.context.status = ExecutionStatus.COMPLETED
        
        except Exception as e:
            self.context.status = ExecutionStatus.FAILED
            self.context.errors.append(str(e))
        
        return self.context
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert workflow to dictionary"""
        return {
            'workflow_id': self.workflow_id,
            'name': self.name,
            'nodes': [
                {
                    'id': node.config.id,
                    'name': node.config.name,
                    'type': node.config.type.value,
                    'config': node.config.config
                }
                for node in self.nodes.values()
            ],
            'connections': self.connections
        }
    
    def to_json(self) -> str:
        """Convert workflow to JSON"""
        return json.dumps(self.to_dict(), indent=2)


class PocketFlow:
    """Main PocketFlow orchestrator"""
    
    def __init__(self):
        self.workflows: Dict[str, Workflow] = {}
    
    def create_workflow(self, workflow_id: str, name: str) -> Workflow:
        """Create a new workflow"""
        workflow = Workflow(workflow_id, name)
        self.workflows[workflow_id] = workflow
        return workflow
    
    def get_workflow(self, workflow_id: str) -> Optional[Workflow]:
        """Get a workflow by ID"""
        return self.workflows.get(workflow_id)
    
    def delete_workflow(self, workflow_id: str) -> bool:
        """Delete a workflow"""
        if workflow_id in self.workflows:
            del self.workflows[workflow_id]
            return True
        return False
    
    def list_workflows(self) -> List[Dict[str, Any]]:
        """List all workflows"""
        return [
            {
                'workflow_id': wf.workflow_id,
                'name': wf.name,
                'node_count': len(wf.nodes)
            }
            for wf in self.workflows.values()
        ]

