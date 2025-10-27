"""
Base node implementations for common workflow operations
"""

from pocketflow_core.pocketflow import Node, NodeConfig, ExecutionContext, NodeType
from typing import Dict, Any


class ProcessNode(Node):
    """Base class for processing nodes with a process method."""

    async def execute(self, context: ExecutionContext, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the node by calling process method."""
        return self.process(inputs)

    def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Override this method in subclasses."""
        return data


class InputNode(Node):
    """Node for accepting input data"""
    
    def __init__(self, config: NodeConfig):
        super().__init__(config)
        if config.type != NodeType.INPUT:
            raise ValueError("InputNode must have type INPUT")
    
    async def execute(self, context: ExecutionContext, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute input node - returns context variables"""
        output_key = self.config.config.get('output_key', 'output')
        
        # Get value from context variables or inputs
        value = context.variables.get(self.config.id)
        if value is None and inputs:
            value = inputs.get('value')
        
        return {output_key: value}


class OutputNode(Node):
    """Node for outputting results"""
    
    def __init__(self, config: NodeConfig):
        super().__init__(config)
        if config.type != NodeType.OUTPUT:
            raise ValueError("OutputNode must have type OUTPUT")
    
    async def execute(self, context: ExecutionContext, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute output node - stores result"""
        input_key = self.config.config.get('input_key', 'input')
        output_key = self.config.config.get('output_key', 'output')
        
        value = inputs.get(input_key)
        
        # Store in context results
        context.results[f"{self.config.id}_output"] = value
        
        return {output_key: value}


class BasicProcessNode(Node):
    """Node for processing data"""

    def __init__(self, config: NodeConfig):
        super().__init__(config)
        if config.type != NodeType.PROCESS:
            raise ValueError("BasicProcessNode must have type PROCESS")

    async def execute(self, context: ExecutionContext, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute process node"""
        operation = self.config.config.get('operation', 'identity')
        input_key = self.config.config.get('input_key', 'input')
        output_key = self.config.config.get('output_key', 'output')

        value = inputs.get(input_key)

        # Apply operation
        if operation == 'identity':
            result = value
        elif operation == 'uppercase' and isinstance(value, str):
            result = value.upper()
        elif operation == 'lowercase' and isinstance(value, str):
            result = value.lower()
        elif operation == 'double' and isinstance(value, (int, float)):
            result = value * 2
        else:
            result = value

        return {output_key: result}


class ConditionNode(Node):
    """Node for conditional branching"""
    
    def __init__(self, config: NodeConfig):
        super().__init__(config)
        if config.type != NodeType.CONDITION:
            raise ValueError("ConditionNode must have type CONDITION")
    
    async def execute(self, context: ExecutionContext, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Execute condition node"""
        condition = self.config.config.get('condition', 'true')
        input_key = self.config.config.get('input_key', 'input')
        
        value = inputs.get(input_key)
        
        # Evaluate condition
        result = self._evaluate_condition(condition, value)
        
        return {
            'condition_result': result,
            'true_branch': 'true' if result else 'false',
            'value': value
        }
    
    def _evaluate_condition(self, condition: str, value: Any) -> bool:
        """Evaluate a condition string"""
        # Simple condition evaluation
        if condition == 'true':
            return True
        elif condition == 'false':
            return False
        elif condition == 'is_not_none':
            return value is not None
        elif condition == 'is_empty':
            return len(value) == 0 if hasattr(value, '__len__') else False
        else:
            return True

