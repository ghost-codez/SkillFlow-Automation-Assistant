"""
Enhanced LLM Client for SkillFlow
Integrates with OpenAI, Anthropic, and Thesys C1
"""
import os
from typing import List, Dict, Any, Optional
from openai import OpenAI
import json


class LLMClient:
    """Unified client for different LLM providers."""
    
    def __init__(self, provider: str = "openai"):
        self.provider = provider
        
        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment")
            self.client = OpenAI(api_key=api_key)
            self.model = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")
        
        elif provider == "c1":
            api_key = os.getenv("THESYS_API_KEY")
            if not api_key:
                raise ValueError("THESYS_API_KEY not found in environment")
            self.client = OpenAI(
                api_key=api_key,
                base_url=os.getenv("THESYS_BASE_URL", "https://api.thesys.dev/v1/embed")
            )
            self.model = os.getenv("THESYS_MODEL", "c1-preview")
        
        elif provider == "anthropic":
            try:
                from anthropic import Anthropic
                api_key = os.getenv("ANTHROPIC_API_KEY")
                if not api_key:
                    raise ValueError("ANTHROPIC_API_KEY not found in environment")
                self.client = Anthropic(api_key=api_key)
                self.model = os.getenv("ANTHROPIC_MODEL", "claude-3-opus-20240229")
            except ImportError:
                raise ImportError("Anthropic package not installed. Run: pip install anthropic")
        
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    def chat(self, messages: List[Dict[str, str]],
             temperature: float = 0.7, max_tokens: int = 2000,
             stream: bool = False, **kwargs) -> Dict[str, Any]:
        """Send a chat completion request."""
        
        if self.provider in ["openai", "c1"]:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=stream,
                **kwargs
            )
            
            if not stream:
                return {
                    "role": response.choices[0].message.role,
                    "content": response.choices[0].message.content,
                    "finish_reason": response.choices[0].finish_reason,
                    "usage": {
                        "prompt_tokens": response.usage.prompt_tokens,
                        "completion_tokens": response.usage.completion_tokens,
                        "total_tokens": response.usage.total_tokens
                    }
                }
        
        elif self.provider == "anthropic":
            system_msg = None
            anthropic_messages = []
            
            for msg in messages:
                if msg["role"] == "system":
                    system_msg = msg["content"]
                else:
                    anthropic_messages.append(msg)
            
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_msg,
                messages=anthropic_messages,
                **kwargs
            )
            
            return {
                "role": "assistant",
                "content": response.content[0].text,
                "stop_reason": response.stop_reason,
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens
                }
            }
    
    def extract_json(self, text: str) -> Optional[Dict[str, Any]]:
        """Extract JSON from LLM response."""
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass
        
        if "```json" in text:
            start = text.find("```json") + 7
            end = text.find("```", start)
            json_str = text[start:end].strip()
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                pass
        
        return None


# Singleton for easy import
_default_client = None


def get_client(provider: str = "openai") -> LLMClient:
    """Get or create LLM client instance."""
    global _default_client
    if _default_client is None:
        _default_client = LLMClient(provider=provider)
    return _default_client


def chat(messages: List[Dict[str, str]], **kwargs) -> Dict[str, Any]:
    """Convenience function for simple chat calls."""
    return get_client().chat(messages, **kwargs)

