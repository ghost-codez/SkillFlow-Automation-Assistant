"""
Example workflow flows
"""

from pocketflow_core.pocketflow import (
    Workflow, NodeConfig, NodeType, PocketFlow
)
from nodes.base_node import InputNode, OutputNode, BasicProcessNode


def create_simple_flow() -> Workflow:
    """Create a simple input -> process -> output flow"""
    
    workflow = Workflow("simple_flow", "Simple Processing Flow")
    
    # Create nodes
    input_config = NodeConfig(
        id="input_1",
        name="Input Node",
        type=NodeType.INPUT,
        outputs=["output"]
    )
    input_node = InputNode(input_config)
    
    process_config = NodeConfig(
        id="process_1",
        name="Process Node",
        type=NodeType.PROCESS,
        config={
            "operation": "uppercase",
            "input_key": "input",
            "output_key": "output"
        },
        inputs=["input"],
        outputs=["output"]
    )
    process_node = BasicProcessNode(process_config)
    
    output_config = NodeConfig(
        id="output_1",
        name="Output Node",
        type=NodeType.OUTPUT,
        inputs=["input"],
        outputs=["output"]
    )
    output_node = OutputNode(output_config)
    
    # Add nodes to workflow
    workflow.add_node(input_node)
    workflow.add_node(process_node)
    workflow.add_node(output_node)
    
    # Connect nodes
    workflow.connect_nodes("input_1", "process_1", "output", "input")
    workflow.connect_nodes("process_1", "output_1", "output", "input")
    
    return workflow


def create_multi_process_flow() -> Workflow:
    """Create a flow with multiple processing steps"""
    
    workflow = Workflow("multi_process_flow", "Multi-Step Processing Flow")
    
    # Input node
    input_config = NodeConfig(
        id="input_1",
        name="Input",
        type=NodeType.INPUT,
        outputs=["output"]
    )
    input_node = InputNode(input_config)
    
    # First process node
    process1_config = NodeConfig(
        id="process_1",
        name="Process 1",
        type=NodeType.PROCESS,
        config={
            "operation": "uppercase",
            "input_key": "input",
            "output_key": "output"
        },
        inputs=["input"],
        outputs=["output"]
    )
    process1_node = BasicProcessNode(process1_config)

    # Second process node
    process2_config = NodeConfig(
        id="process_2",
        name="Process 2",
        type=NodeType.PROCESS,
        config={
            "operation": "identity",
            "input_key": "input",
            "output_key": "output"
        },
        inputs=["input"],
        outputs=["output"]
    )
    process2_node = BasicProcessNode(process2_config)
    
    # Output node
    output_config = NodeConfig(
        id="output_1",
        name="Output",
        type=NodeType.OUTPUT,
        inputs=["input"],
        outputs=["output"]
    )
    output_node = OutputNode(output_config)
    
    # Add nodes
    workflow.add_node(input_node)
    workflow.add_node(process1_node)
    workflow.add_node(process2_node)
    workflow.add_node(output_node)
    
    # Connect nodes
    workflow.connect_nodes("input_1", "process_1", "output", "input")
    workflow.connect_nodes("process_1", "process_2", "output", "input")
    workflow.connect_nodes("process_2", "output_1", "output", "input")
    
    return workflow


def create_example_flows() -> PocketFlow:
    """Create a PocketFlow instance with example workflows"""
    
    pf = PocketFlow()
    
    # Add simple flow
    simple_flow = create_simple_flow()
    pf.workflows[simple_flow.workflow_id] = simple_flow
    
    # Add multi-process flow
    multi_flow = create_multi_process_flow()
    pf.workflows[multi_flow.workflow_id] = multi_flow
    
    return pf

