"""
SkillFlow-specific nodes for automation, learning, and discovery
"""
from typing import Any, Dict
from nodes.base_node import ProcessNode
from utils.llm_client import get_client
import json


class ConversationInputNode(ProcessNode):
    """Validates and processes user conversational input."""
    
    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        user_input = data.get("user_input", "")
        
        if not user_input or not user_input.strip():
            return {
                **data,
                "valid": False,
                "error": "Empty input provided"
            }
        
        if len(user_input) > 5000:
            return {
                **data,
                "valid": False,
                "error": "Input too long (max 5000 characters)"
            }
        
        return {
            **data,
            "valid": True,
            "validated_input": user_input.strip(),
            "char_count": len(user_input),
            "word_count": len(user_input.split())
        }


class IntentClassifierNode(ProcessNode):
    """Classifies user intent using LLM."""
    
    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        user_input = data.get("validated_input", "")
        
        messages = [
            {
                "role": "system",
                "content": """You are an intent classifier. Classify into:
- discovery: Identify automation opportunities
- learning: Learn or improve skills
- automation: Generate automation code
- general: General conversation
Respond with ONLY the category name."""
            },
            {"role": "user", "content": f"User input: {user_input}"}
        ]
        
        try:
            client = get_client()
            response = client.chat(messages, temperature=0.3, max_tokens=50)
            intent = response["content"].strip().lower()
            
            valid_intents = ["discovery", "learning", "automation", "general"]
            if intent not in valid_intents:
                intent = "general"
            
            return {
                **data,
                "intent": intent,
                "intent_confidence": 0.8
            }
        except Exception as e:
            return {
                **data,
                "intent": "general",
                "intent_confidence": 0.5,
                "error": str(e)
            }


class ProcessAnalysisNode(ProcessNode):
    """Analyzes workflow to identify automation opportunities."""
    
    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        workflow_description = data.get("validated_input", "")
        
        prompt = f"""Analyze this workflow and extract tasks in JSON:
{workflow_description}

Respond with JSON:
{{
"tasks": [
{{
"name": "task name",
"frequency": "daily|weekly|monthly",
"time_minutes": 30,
"description": "what it involves"
}}
]
}}"""
        
        messages = [
            {"role": "system", "content": "You are a workflow analysis expert."},
            {"role": "user", "content": prompt}
        ]
        
        try:
            client = get_client()
            response = client.chat(messages, temperature=0.3, max_tokens=1500)
            analysis = client.extract_json(response["content"])
            
            if not analysis:
                raise ValueError("Could not parse analysis")
            
            # Score opportunities
            tasks = analysis.get("tasks", [])
            opportunities = []
            
            for task in tasks:
                score = self._calculate_score(task)
                if score > 5:
                    opportunities.append({
                        **task,
                        "automation_score": score,
                        "estimated_roi": self._calculate_roi(task)
                    })
            
            return {
                **data,
                "analysis_success": True,
                "tasks": tasks,
                "opportunities": sorted(opportunities,
                    key=lambda x: x["automation_score"], reverse=True),
                "total_opportunities": len(opportunities)
            }
        except Exception as e:
            return {
                **data,
                "analysis_success": False,
                "error": str(e),
                "opportunities": []
            }
    
    def _calculate_score(self, task: Dict[str, Any]) -> float:
        """Calculate automation potential score."""
        freq_scores = {"daily": 5, "weekly": 4, "monthly": 3}
        time_minutes = task.get("time_minutes", 0)
        frequency = task.get("frequency", "monthly")
        freq_score = freq_scores.get(frequency, 2)
        time_score = min(5, time_minutes / 12)
        return freq_score + time_score
    
    def _calculate_roi(self, task: Dict[str, Any]) -> float:
        """Estimate ROI for automation."""
        time_minutes = task.get("time_minutes", 0)
        frequency = task.get("frequency", "monthly")
        freq_multiplier = {"daily": 20, "weekly": 4, "monthly": 1}
        monthly_savings = time_minutes * freq_multiplier.get(frequency, 1)
        implementation_hours = 5
        return round((monthly_savings / 60) / implementation_hours, 2)


class CodeGenerationNode(ProcessNode):
    """Generates automation code with explanations."""
    
    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        task = data.get("task_description", data.get("validated_input", ""))
        skill_level = data.get("skill_level", "intermediate")
        
        style_guide = {
            "beginner": "Use simple code with extensive comments.",
            "intermediate": "Use best practices with DISTINCTION markers.",
            "advanced": "Use advanced patterns, focus on optimization."
        }
        
        prompt = f"""Generate Python automation code for:
{task}

Style: {style_guide.get(skill_level, style_guide["intermediate"])}

Include:
1. Production-ready code with error handling
2. DISTINCTION comments for key patterns
3. Example usage

Format as:
```python
# Code here
```

Then explain how it works and key learnings."""
        
        messages = [
            {"role": "system", "content": f"You are an expert automation engineer writing for {skill_level} developers."},
            {"role": "user", "content": prompt}
        ]
        
        try:
            client = get_client()
            response = client.chat(messages, temperature=0.5, max_tokens=2500)
            content = response["content"]
            
            # Extract code
            code = self._extract_code(content)
            explanation = self._extract_explanation(content)
            
            return {
                **data,
                "generation_success": True,
                "code": code,
                "explanation": explanation,
                "distinctions": self._extract_distinctions(content)
            }
        except Exception as e:
            return {
                **data,
                "generation_success": False,
                "error": str(e)
            }
    
    def _extract_code(self, text: str) -> str:
        """Extract code from markdown."""
        if "```python" in text:
            start = text.find("```python") + 9
            end = text.find("```", start)
            return text[start:end].strip()
        return text
    
    def _extract_explanation(self, text: str) -> str:
        """Extract explanation after code."""
        if "```" in text:
            last_end = text.rfind("```")
            return text[last_end + 3:].strip()
        return text
    
    def _extract_distinctions(self, text: str) -> list:
        """Extract DISTINCTION markers."""
        distinctions = []
        for line in text.split("\n"):
            if "DISTINCTION" in line:
                dist = line.split("DISTINCTION:")[-1].strip()
                if dist:
                    distinctions.append(dist)
        return distinctions


class SkillAssessmentNode(ProcessNode):
    """Assesses user skills and identifies gaps."""
    
    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        user_input = data.get("validated_input", "")
        
        prompt = f"""Assess automation skills from this input:
{user_input}

Respond in JSON:
{{
"overall_level": "beginner|intermediate|advanced",
"strengths": ["list"],
"gaps": ["list"],
"recommended_focus": ["list"]
}}"""
        
        messages = [
            {"role": "system", "content": "You are a skill assessment expert."},
            {"role": "user", "content": prompt}
        ]
        
        try:
            client = get_client()
            response = client.chat(messages, temperature=0.3, max_tokens=1000)
            assessment = client.extract_json(response["content"])
            
            if not assessment:
                raise ValueError("Could not parse assessment")
            
            return {
                **data,
                "assessment_success": True,
                "skill_level": assessment.get("overall_level", "intermediate"),
                "strengths": assessment.get("strengths", []),
                "skill_gaps": assessment.get("gaps", []),
                "focus_areas": assessment.get("recommended_focus", [])
            }
        except Exception as e:
            return {
                **data,
                "assessment_success": False,
                "error": str(e),
                "skill_level": "intermediate"
            }

