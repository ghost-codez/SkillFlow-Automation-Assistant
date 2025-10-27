#!/usr/bin/env python3
"""
SkillFlow Automation Assistant
Main entry point with CLI interface
"""

import os
import asyncio
from dotenv import load_dotenv
from flows.skillflow_workflows import (
    create_discovery_flow,
    create_automation_flow,
    create_learning_flow
)

# Load environment
load_dotenv()


def print_header():
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        SkillFlow Automation Assistant                    ║
║                                                           ║
║        Discover automation opportunities                 ║
║        Generate automation code                          ║
║        Assess skills and learn                           ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
""")


async def main():
    print_header()

    # Check API key
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not found in .env file")
        print("   Please add your OpenAI API key to continue.\n")
        return

    print("Select a workflow:")
    print("1. Discovery - Find automation opportunities")
    print("2. Automation - Generate automation code")
    print("3. Learning - Assess skills and get learning path")
    print("4. Exit\n")

    choice = input("Enter choice (1-4): ").strip()

    if choice == "1":
        await run_discovery()
    elif choice == "2":
        await run_automation()
    elif choice == "3":
        await run_learning()
    elif choice == "4":
        print("Goodbye!")
    else:
        print("Invalid choice")


async def run_discovery():
    """Run discovery workflow."""
    print("\n" + "="*60)
    print("AUTOMATION DISCOVERY")
    print("="*60)

    workflow_desc = input("\nDescribe your workflow: ").strip()
    if not workflow_desc:
        print("No input provided")
        return

    print("\n⏳ Analyzing workflow...")

    try:
        flow = create_discovery_flow()
        context = await flow.execute({"user_input": workflow_desc})

        # Get results from the last node
        results = context.results.get("output", {})

        if results.get("analysis_success"):
            opportunities = results.get("opportunities", [])
            print(f"\n✅ Found {len(opportunities)} automation opportunities:\n")

            for i, opp in enumerate(opportunities[:5], 1):
                print(f"{i}. {opp.get('name', 'Unknown')}")
                print(f"   Frequency: {opp.get('frequency', 'N/A')}")
                print(f"   Time: {opp.get('time_minutes', 0)} min")
                print(f"   Score: {opp.get('automation_score', 0):.1f}")
                print(f"   ROI: {opp.get('estimated_roi', 0)}:1\n")
        else:
            print(f"\n❌ Error: {results.get('error', 'Unknown error')}")

    except Exception as e:
        print(f"\n❌ Error: {e}")


async def run_automation():
    """Run automation code generation."""
    print("\n" + "="*60)
    print("CODE GENERATION")
    print("="*60)

    task = input("\nWhat do you want to automate? ").strip()
    skill = input("Your skill level (beginner/intermediate/advanced): ").strip()

    if not task:
        print("No task provided")
        return

    print("\n⏳ Generating code...")

    try:
        flow = create_automation_flow()
        context = await flow.execute({
            "user_input": task,
            "task_description": task,
            "skill_level": skill or "intermediate"
        })

        results = context.results.get("output", {})

        if results.get("generation_success"):
            print("\n✅ Code generated:\n")
            print("```python")
            print(results.get("code", ""))
            print("```\n")

            if results.get("explanation"):
                print("📖 Explanation:")
                print(results["explanation"])

            if results.get("distinctions"):
                print("\n🎯 Key Distinctions:")
                for dist in results["distinctions"]:
                    print(f"   • {dist}")
        else:
            print(f"\n❌ Error: {results.get('error', 'Unknown error')}")

    except Exception as e:
        print(f"\n❌ Error: {e}")


async def run_learning():
    """Run skill assessment."""
    print("\n" + "="*60)
    print("SKILL ASSESSMENT")
    print("="*60)

    context_input = input("\nTell me about your automation experience: ").strip()
    if not context_input:
        print("No input provided")
        return

    print("\n⏳ Assessing skills...")

    try:
        flow = create_learning_flow()
        context = await flow.execute({"user_input": context_input})

        results = context.results.get("output", {})

        if results.get("assessment_success"):
            print(f"\n✅ Assessment complete:\n")
            print(f"Overall Level: {results.get('skill_level', 'intermediate').upper()}\n")

            if results.get("strengths"):
                print("Strengths:")
                for strength in results["strengths"]:
                    print(f"   ✓ {strength}")

            if results.get("skill_gaps"):
                print("\nAreas to develop:")
                for gap in results["skill_gaps"]:
                    print(f"   → {gap}")

            if results.get("focus_areas"):
                print("\nRecommended focus:")
                for area in results["focus_areas"]:
                    print(f"   • {area}")
        else:
            print(f"\n❌ Error: {results.get('error', 'Unknown error')}")

    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nInterrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")

