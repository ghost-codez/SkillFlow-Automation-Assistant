"""
Complete SkillFlow workflows for discovery, automation, and learning
"""
from pocketflow_core.pocketflow import Workflow, NodeConfig, NodeType
from nodes.skillflow_nodes import (
    ConversationInputNode,
    IntentClassifierNode,
    ProcessAnalysisNode,
    CodeGenerationNode,
    SkillAssessmentNode
)
from nodes.base_node import InputNode, OutputNode


def create_discovery_flow() -> Workflow:
    """Create automation opportunity discovery flow."""
    workflow = Workflow("discovery_flow", "Automation Discovery Flow")
    
    # Create nodes
    input_config = NodeConfig(
        id="input",
        name="Input Validation",
        type=NodeType.INPUT,
        outputs=["output"]
    )
    input_node = ConversationInputNode(input_config)
    
    intent_config = NodeConfig(
        id="intent",
        name="Intent Classification",
        type=NodeType.PROCESS,
        inputs=["input"],
        outputs=["output"]
    )
    intent_node = IntentClassifierNode(intent_config)
    
    analysis_config = NodeConfig(
        id="analysis",
        name="Process Analysis",
        type=NodeType.PROCESS,
        inputs=["input"],
        outputs=["output"]
    )
    analysis_node = ProcessAnalysisNode(analysis_config)
    
    output_config = NodeConfig(
        id="output",
        name="Output",
        type=NodeType.OUTPUT,
        inputs=["input"],
        outputs=["output"]
    )
    output_node = OutputNode(output_config)
    
    # Add nodes
    workflow.add_node(input_node)
    workflow.add_node(intent_node)
    workflow.add_node(analysis_node)
    workflow.add_node(output_node)
    
    # Connect nodes
    workflow.connect_nodes("input", "intent", "output", "input")
    workflow.connect_nodes("intent", "analysis", "output", "input")
    workflow.connect_nodes("analysis", "output", "output", "input")
    
    return workflow


def create_automation_flow() -> Workflow:
    """Create code generation flow."""
    workflow = Workflow("automation_flow", "Code Generation Flow")
    
    input_config = NodeConfig(
        id="input",
        name="Input Validation",
        type=NodeType.INPUT,
        outputs=["output"]
    )
    input_node = ConversationInputNode(input_config)
    
    code_config = NodeConfig(
        id="generate",
        name="Code Generation",
        type=NodeType.PROCESS,
        inputs=["input"],
        outputs=["output"]
    )
    code_node = CodeGenerationNode(code_config)
    
    output_config = NodeConfig(
        id="output",
        name="Output",
        type=NodeType.OUTPUT,
        inputs=["input"],
        outputs=["output"]
    )
    output_node = OutputNode(output_config)
    
    # Add nodes
    workflow.add_node(input_node)
    workflow.add_node(code_node)
    workflow.add_node(output_node)
    
    # Connect nodes
    workflow.connect_nodes("input", "generate", "output", "input")
    workflow.connect_nodes("generate", "output", "output", "input")
    
    return workflow


def create_learning_flow() -> Workflow:
    """Create skill assessment and learning flow."""
    workflow = Workflow("learning_flow", "Skill Assessment Flow")
    
    input_config = NodeConfig(
        id="input",
        name="Input Validation",
        type=NodeType.INPUT,
        outputs=["output"]
    )
    input_node = ConversationInputNode(input_config)
    
    assess_config = NodeConfig(
        id="assess",
        name="Skill Assessment",
        type=NodeType.PROCESS,
        inputs=["input"],
        outputs=["output"]
    )
    assess_node = SkillAssessmentNode(assess_config)
    
    output_config = NodeConfig(
        id="output",
        name="Output",
        type=NodeType.OUTPUT,
        inputs=["input"],
        outputs=["output"]
    )
    output_node = OutputNode(output_config)
    
    # Add nodes
    workflow.add_node(input_node)
    workflow.add_node(assess_node)
    workflow.add_node(output_node)
    
    # Connect nodes
    workflow.connect_nodes("input", "assess", "output", "input")
    workflow.connect_nodes("assess", "output", "output", "input")
    
    return workflow

