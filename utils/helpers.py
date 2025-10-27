"""
Utility helper functions and LLM client
"""

import json
import os
from typing import Dict, Any, List, Optional
from pocketflow_core.pocketflow import Workflow, ExecutionContext


def save_workflow_to_file(workflow: Workflow, filepath: str) -> None:
    """Save a workflow to a JSON file"""
    with open(filepath, 'w') as f:
        f.write(workflow.to_json())


def load_workflow_from_file(filepath: str) -> Dict[str, Any]:
    """Load a workflow from a JSON file"""
    with open(filepath, 'r') as f:
        return json.load(f)


def format_execution_result(context: ExecutionContext) -> Dict[str, Any]:
    """Format execution context for display"""
    return {
        'workflow_id': context.workflow_id,
        'execution_id': context.execution_id,
        'status': context.status.value,
        'results': context.results,
        'errors': context.errors,
        'variables': context.variables
    }


def print_execution_summary(context: ExecutionContext) -> None:
    """Print a summary of workflow execution"""
    print("\n" + "="*50)
    print("WORKFLOW EXECUTION SUMMARY")
    print("="*50)
    print(f"Workflow ID: {context.workflow_id}")
    print(f"Execution ID: {context.execution_id}")
    print(f"Status: {context.status.value}")
    
    if context.results:
        print("\nResults:")
        for node_id, result in context.results.items():
            print(f"  {node_id}: {result}")
    
    if context.errors:
        print("\nErrors:")
        for error in context.errors:
            print(f"  - {error}")
    
    print("="*50 + "\n")


def validate_workflow_structure(workflow: Workflow) -> List[str]:
    """Validate workflow structure and return list of issues"""
    issues = []
    
    # Check for isolated nodes
    connected_nodes = set()
    for conn in workflow.connections:
        connected_nodes.add(conn['source'])
        connected_nodes.add(conn['target'])
    
    for node_id in workflow.nodes:
        if node_id not in connected_nodes:
            issues.append(f"Node {node_id} is not connected to any other node")
    
    # Check for circular dependencies
    visited = set()
    rec_stack = set()
    
    def has_cycle(node_id: str) -> bool:
        visited.add(node_id)
        rec_stack.add(node_id)
        
        for conn in workflow.connections:
            if conn['source'] == node_id:
                target = conn['target']
                if target not in visited:
                    if has_cycle(target):
                        return True
                elif target in rec_stack:
                    return True
        
        rec_stack.remove(node_id)
        return False
    
    for node_id in workflow.nodes:
        if node_id not in visited:
            if has_cycle(node_id):
                issues.append("Workflow contains circular dependencies")
                break
    
    return issues


def merge_workflows(workflow1: Workflow, workflow2: Workflow) -> Workflow:
    """Merge two workflows into one"""
    from pocketflow_core.pocketflow import Workflow
    
    merged = Workflow(
        f"{workflow1.workflow_id}_merged_{workflow2.workflow_id}",
        f"Merged: {workflow1.name} + {workflow2.name}"
    )
    
    # Add all nodes from both workflows
    for node_id, node in workflow1.nodes.items():
        merged.add_node(node)
    
    for node_id, node in workflow2.nodes.items():
        merged.add_node(node)
    
    # Add all connections from both workflows
    merged.connections.extend(workflow1.connections)
    merged.connections.extend(workflow2.connections)
    
    return merged

