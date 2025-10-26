"""
Test workflow functionality
"""

import asyncio
from pocketflow_core.pocketflow import PocketFlow, NodeConfig, NodeType
from nodes.base_node import InputNode, OutputNode, ProcessNode
from flows.example_flow import create_simple_flow, create_multi_process_flow
from utils.helpers import print_execution_summary, validate_workflow_structure


async def test_simple_workflow():
    """Test a simple workflow"""
    print("\n" + "="*50)
    print("TEST: Simple Workflow")
    print("="*50)
    
    workflow = create_simple_flow()
    
    # Validate structure
    issues = validate_workflow_structure(workflow)
    if issues:
        print("Validation issues:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("✓ Workflow structure is valid")
    
    # Execute workflow
    context = await workflow.execute({
        'input_1': 'hello world'
    })
    
    print_execution_summary(context)
    return context


async def test_multi_process_workflow():
    """Test a multi-process workflow"""
    print("\n" + "="*50)
    print("TEST: Multi-Process Workflow")
    print("="*50)
    
    workflow = create_multi_process_flow()
    
    # Validate structure
    issues = validate_workflow_structure(workflow)
    if issues:
        print("Validation issues:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("✓ Workflow structure is valid")
    
    # Execute workflow
    context = await workflow.execute({
        'input_1': 'test data'
    })
    
    print_execution_summary(context)
    return context


async def test_pocketflow_orchestrator():
    """Test PocketFlow orchestrator"""
    print("\n" + "="*50)
    print("TEST: PocketFlow Orchestrator")
    print("="*50)
    
    pf = PocketFlow()
    
    # Create a workflow
    workflow = pf.create_workflow("test_workflow", "Test Workflow")
    
    # Add nodes
    input_config = NodeConfig(
        id="input",
        name="Input",
        type=NodeType.INPUT,
        outputs=["output"]
    )
    input_node = InputNode(input_config)
    workflow.add_node(input_node)
    
    output_config = NodeConfig(
        id="output",
        name="Output",
        type=NodeType.OUTPUT,
        inputs=["input"]
    )
    output_node = OutputNode(output_config)
    workflow.add_node(output_node)
    
    # Connect nodes
    workflow.connect_nodes("input", "output", "output", "input")
    
    # List workflows
    workflows = pf.list_workflows()
    print(f"✓ Created {len(workflows)} workflow(s)")
    for wf in workflows:
        print(f"  - {wf['name']} ({wf['node_count']} nodes)")
    
    # Execute workflow
    context = await workflow.execute({'input': 'test'})
    print_execution_summary(context)


async def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("SKILLFLOW AUTOMATION ASSISTANT - WORKFLOW TESTS")
    print("="*60)
    
    try:
        await test_simple_workflow()
        await test_multi_process_workflow()
        await test_pocketflow_orchestrator()
        
        print("\n" + "="*60)
        print("✓ ALL TESTS COMPLETED SUCCESSFULLY")
        print("="*60 + "\n")
    
    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())

