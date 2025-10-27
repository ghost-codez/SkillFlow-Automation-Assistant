"""
SkillFlow API with Thesys C1 Generative UI Integration
FastAPI backend for automation discovery, code generation, and skill assessment
"""

import os
import asyncio
import json
from typing import Optional, List, Dict, Any
from datetime import datetime

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import uvicorn

from flows.skillflow_workflows import (
    create_discovery_flow,
    create_automation_flow,
    create_learning_flow
)
from utils.llm_client import get_client

# ============================================================================
# MODELS
# ============================================================================

class DiscoveryRequest(BaseModel):
    """Request model for discovery workflow"""
    workflow_description: str
    skill_level: Optional[str] = "intermediate"


class AutomationRequest(BaseModel):
    """Request model for automation workflow"""
    task_description: str
    skill_level: Optional[str] = "intermediate"


class LearningRequest(BaseModel):
    """Request model for learning workflow"""
    experience_description: str


class APIResponse(BaseModel):
    """Standard API response model"""
    success: bool
    workflow: str
    timestamp: str
    data: Dict[str, Any]
    ui_components: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


# ============================================================================
# FASTAPI APP SETUP
# ============================================================================

app = FastAPI(
    title="SkillFlow API",
    description="Automation discovery, code generation, and skill assessment with Thesys C1 UI",
    version="1.0.0"
)

# Enable CORS for web interface
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def print_header():
    """Print startup header"""
    print("\n" + "="*70)
    print("║" + " "*68 + "║")
    print("║" + "  SkillFlow API with Thesys C1 Generative UI".center(68) + "║")
    print("║" + " "*68 + "║")
    print("║" + "  Starting API server...".center(68) + "║")
    print("║" + "  URL: http://localhost:8000".center(68) + "║")
    print("║" + "  Docs: http://localhost:8000/docs".center(68) + "║")
    print("║" + " "*68 + "║")
    print("="*70 + "\n")


async def generate_c1_ui(workflow_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Generate UI components using Thesys C1 API
    
    This would integrate with Thesys C1 to generate interactive UI components
    For now, we'll create a structured response that the frontend can render
    """
    try:
        client = get_client(provider="c1")
        
        # Create a prompt for C1 to generate UI specification
        if workflow_type == "discovery":
            prompt = f"""Generate a beautiful UI specification for displaying automation opportunities.
            Data: {json.dumps(data)}
            
            Return JSON with:
            - cards: array of opportunity cards with priority badges
            - charts: ROI visualization data
            - summary: key metrics
            """
        elif workflow_type == "automation":
            prompt = f"""Generate a beautiful UI specification for displaying generated code.
            Data: {json.dumps(data)}
            
            Return JSON with:
            - code_viewer: syntax-highlighted code display
            - explanation: formatted explanation
            - distinctions: highlighted key learnings
            - tabs: explanation, learnings, next steps
            """
        else:  # learning
            prompt = f"""Generate a beautiful UI specification for displaying skill assessment.
            Data: {json.dumps(data)}
            
            Return JSON with:
            - skill_badge: overall skill level
            - strengths: green highlighted strengths
            - areas_to_develop: yellow highlighted areas
            - recommendations: purple highlighted recommendations
            - progress: visual progress indicators
            """
        
        # Call C1 API
        response = client.chat([
            {"role": "system", "content": "You are a UI/UX designer. Generate JSON UI specifications."},
            {"role": "user", "content": prompt}
        ])
        
        # Extract JSON from response
        ui_spec = client.extract_json(response.get("content", "{}"))
        return ui_spec
        
    except Exception as e:
        print(f"C1 UI generation error: {e}")
        # Return default UI structure if C1 fails
        return {"error": str(e), "fallback": True}


# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "SkillFlow API"
    }


# ============================================================================
# DISCOVERY ENDPOINT
# ============================================================================

@app.post("/discover", response_model=APIResponse)
async def discover(request: DiscoveryRequest):
    """
    Discover automation opportunities in a workflow
    
    Takes a workflow description and returns:
    - Identified automation opportunities
    - ROI analysis
    - Priority scoring
    - Visual UI components via Thesys C1
    """
    try:
        # Create and execute discovery flow
        flow = create_discovery_flow()
        context = await flow.execute({
            "user_input": request.workflow_description,
            "skill_level": request.skill_level
        })
        
        # Extract results
        results = context.results.get("output", {})
        
        # Prepare response data
        opportunities = results.get("opportunities", [])
        
        # Generate UI components
        ui_components = await generate_c1_ui("discovery", {
            "opportunities": opportunities,
            "analysis_success": results.get("analysis_success", False)
        })
        
        return APIResponse(
            success=True,
            workflow="discovery",
            timestamp=datetime.now().isoformat(),
            data={
                "opportunities": opportunities,
                "analysis_success": results.get("analysis_success", False),
                "total_opportunities": len(opportunities)
            },
            ui_components=ui_components
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            workflow="discovery",
            timestamp=datetime.now().isoformat(),
            data={},
            error=str(e)
        )


# ============================================================================
# AUTOMATION ENDPOINT
# ============================================================================

@app.post("/generate", response_model=APIResponse)
async def generate(request: AutomationRequest):
    """
    Generate automation code for a task
    
    Takes a task description and skill level, returns:
    - Generated Python code
    - Detailed explanation
    - Key distinctions and learnings
    - Visual code viewer via Thesys C1
    """
    try:
        # Create and execute automation flow
        flow = create_automation_flow()
        context = await flow.execute({
            "user_input": request.task_description,
            "skill_level": request.skill_level
        })
        
        # Extract results
        results = context.results.get("output", {})
        
        # Prepare response data
        code = results.get("generated_code", "")
        explanation = results.get("explanation", "")
        distinctions = results.get("distinctions", [])
        
        # Generate UI components
        ui_components = await generate_c1_ui("automation", {
            "code": code,
            "explanation": explanation,
            "distinctions": distinctions,
            "skill_level": request.skill_level
        })
        
        return APIResponse(
            success=True,
            workflow="automation",
            timestamp=datetime.now().isoformat(),
            data={
                "generated_code": code,
                "explanation": explanation,
                "distinctions": distinctions,
                "skill_level": request.skill_level
            },
            ui_components=ui_components
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            workflow="automation",
            timestamp=datetime.now().isoformat(),
            data={},
            error=str(e)
        )


# ============================================================================
# LEARNING ENDPOINT
# ============================================================================

@app.post("/assess", response_model=APIResponse)
async def assess(request: LearningRequest):
    """
    Assess automation skills and provide learning recommendations
    
    Takes experience description, returns:
    - Skill level assessment
    - Identified strengths
    - Areas for development
    - Personalized learning recommendations
    - Visual skill matrix via Thesys C1
    """
    try:
        # Create and execute learning flow
        flow = create_learning_flow()
        context = await flow.execute({
            "user_input": request.experience_description
        })
        
        # Extract results
        results = context.results.get("output", {})
        
        # Prepare response data
        skill_level = results.get("skill_level", "intermediate")
        strengths = results.get("strengths", [])
        areas_to_develop = results.get("areas_to_develop", [])
        recommendations = results.get("recommendations", [])
        
        # Generate UI components
        ui_components = await generate_c1_ui("learning", {
            "skill_level": skill_level,
            "strengths": strengths,
            "areas_to_develop": areas_to_develop,
            "recommendations": recommendations
        })
        
        return APIResponse(
            success=True,
            workflow="learning",
            timestamp=datetime.now().isoformat(),
            data={
                "skill_level": skill_level,
                "strengths": strengths,
                "areas_to_develop": areas_to_develop,
                "recommendations": recommendations
            },
            ui_components=ui_components
        )
        
    except Exception as e:
        return APIResponse(
            success=False,
            workflow="learning",
            timestamp=datetime.now().isoformat(),
            data={},
            error=str(e)
        )


# ============================================================================
# STARTUP
# ============================================================================

if __name__ == "__main__":
    print_header()
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )

