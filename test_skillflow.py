#!/usr/bin/env python3
"""
Test SkillFlow functionality
"""

import asyncio
from flows.skillflow_workflows import (
    create_discovery_flow,
    create_automation_flow,
    create_learning_flow
)


async def test_workflows():
    """Test all SkillFlow workflows"""
    print("\n" + "="*60)
    print("SKILLFLOW WORKFLOW TESTS")
    print("="*60)
    
    # Test 1: Discovery Flow
    print("\n[TEST 1] Discovery Flow")
    print("-" * 60)
    try:
        flow = create_discovery_flow()
        print(f"✓ Created discovery flow: {flow.name}")
        print(f"  Nodes: {len(flow.nodes)}")
        print(f"  Connections: {len(flow.connections)}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Test 2: Automation Flow
    print("\n[TEST 2] Automation Flow")
    print("-" * 60)
    try:
        flow = create_automation_flow()
        print(f"✓ Created automation flow: {flow.name}")
        print(f"  Nodes: {len(flow.nodes)}")
        print(f"  Connections: {len(flow.connections)}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Test 3: Learning Flow
    print("\n[TEST 3] Learning Flow")
    print("-" * 60)
    try:
        flow = create_learning_flow()
        print(f"✓ Created learning flow: {flow.name}")
        print(f"  Nodes: {len(flow.nodes)}")
        print(f"  Connections: {len(flow.connections)}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Test 4: LLM Client
    print("\n[TEST 4] LLM Client")
    print("-" * 60)
    try:
        from utils.llm_client import get_client
        client = get_client()
        print(f"✓ LLM Client initialized")
        print(f"  Provider: {client.provider}")
        print(f"  Model: {client.model}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Test 5: Node Imports
    print("\n[TEST 5] SkillFlow Nodes")
    print("-" * 60)
    try:
        from nodes.skillflow_nodes import (
            ConversationInputNode,
            IntentClassifierNode,
            ProcessAnalysisNode,
            CodeGenerationNode,
            SkillAssessmentNode
        )
        print("✓ All SkillFlow nodes imported successfully")
        print("  - ConversationInputNode")
        print("  - IntentClassifierNode")
        print("  - ProcessAnalysisNode")
        print("  - CodeGenerationNode")
        print("  - SkillAssessmentNode")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print("\n" + "="*60)
    print("✅ ALL TESTS COMPLETED")
    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(test_workflows())

