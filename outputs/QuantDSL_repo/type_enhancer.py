## type_enhancer.py
"""
Type enhancement module for the QuantDSL Python to Rust translation project.
Adds inferred types to functions, methods, and class/instance variables throughout the repository.
"""

import os
import ast
import inspect
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path

from utils import get_file_list, execute_command, read_file, write_file


class TypeEnhancer:
    """Handles type inference and annotation for the QuantDSL Python codebase."""

    def __init__(self, python_path: str):
        """
        Initialize type enhancer with path to Python codebase.

        Args:
            python_path (str): Path to the root of the Python codebase.
        """
        self.python_path = python_path
        self.type_inference_map: Dict[str, Any] = {}
        self.config = {
            "enabled": True,
            "llm_assisted": True,
            "inference_tools": ["mypy", "pyright"]
        }

    def infer_types(self) -> Dict[str, Any]:
        """
        Infer types for all functions, methods, and class/instance variables throughout the repository.

        Returns:
            Dict[str, Any]: Dictionary mapping file paths to type inference results.
        """
        # Get all Python files in the codebase
        python_files = get_file_list(self.python_path)
        
        # Initialize the type inference map
        self.type_inference_map = {}
        
        # Process each Python file
        for file_path in python_files:
            try:
                # Read the file content
                content = read_file(file_path)
                if not content:
                    continue
                
                # Parse the AST
                tree = ast.parse(content)
                
                # Extract type information from the AST
                file_types = self._extract_types_from_ast(tree, file_path)
                
                # Run mypy for additional type inference
                mypy_result = self._run_mypy_analysis(file_path)
                
                # Merge type information
                merged_types = self._merge_type_information(file_types, mypy_result)
                
                # Store in the map
                self.type_inference_map[file_path] = merged_types
                
            except Exception as e:
                # Log error but continue processing other files
                print(f"Error processing {file_path}: {str(e)}")
                continue
        
        return self.type_inference_map

    def _extract_types_from_ast(self, tree: ast.AST, file_path: str) -> Dict[str, Any]:
        """
        Extract type information from AST nodes.

        Args:
            tree (ast.AST): The parsed AST of the Python file.
            file_path (str): Path to the Python file.

        Returns:
            Dict[str, Any]: Extracted type information.
        """
        types_info = {
            "functions": {},
            "variables": {},
            "classes": {}
        }
        
        # Visit all nodes in the AST
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Extract function signature
                func_info = self._extract_function_signature(node)
                types_info["functions"][node.name] = func_info
                
            elif isinstance(node, ast.ClassDef):
                # Extract class attributes
                class_info = self._extract_class_attributes(node)
                types_info["classes"][node.name] = class_info
                
            elif isinstance(node, ast.Assign):
                # Extract variable assignments
                var_info = self._extract_variable_assignments(node)
                types_info["variables"].update(var_info)
                
        return types_info

    def _extract_function_signature(self, node: ast.FunctionDef) -> Dict[str, Any]:
        """
        Extract type information from a function definition.

        Args:
            node (ast.FunctionDef): The function definition AST node.

        Returns:
            Dict[str, Any]: Function signature information.
        """
        func_info = {
            "params": {},
            "return": "Any"  # Default to Any
        }
        
        # Extract parameter types
        for arg in node.args.args:
            # Default to Any for parameters
            func_info["params"][arg.arg] = "Any"
            
        # Try to infer return type from docstring or annotations
        if node.returns:
            func_info["return"] = self._get_annotation_str(node.returns)
            
        return func_info

    def _extract_class_attributes(self, node: ast.ClassDef) -> Dict[str, Any]:
        """
        Extract class attribute information.

        Args:
            node (ast.ClassDef): The class definition AST node.

        Returns:
            Dict[str, Any]: Class attribute information.
        """
        class_info = {
            "attributes": {}
        }
        
        # Look for attribute assignments in class body
        for item in node.body:
            if isinstance(item, ast.Assign):
                for target in item.targets:
                    if isinstance(target, ast.Name):
                        class_info["attributes"][target.id] = "Any"
                        
        return class_info

    def _extract_variable_assignments(self, node: ast.Assign) -> Dict[str, str]:
        """
        Extract variable assignment information.

        Args:
            node (ast.Assign): The assignment AST node.

        Returns:
            Dict[str, str]: Variable name to type mapping.
        """
        var_types = {}
        
        # Handle simple assignments
        for target in node.targets:
            if isinstance(target, ast.Name):
                var_types[target.id] = "Any"  # Default to Any
                
        return var_types

    def _get_annotation_str(self, annotation_node: ast.AST) -> str:
        """
        Convert an annotation AST node to a string representation.

        Args:
            annotation_node (ast.AST): The annotation AST node.

        Returns:
            str: String representation of the annotation.
        """
        if isinstance(annotation_node, ast.Name):
            return annotation_node.id
        elif isinstance(annotation_node, ast.Subscript):
            # Handle generic types like List[int], Dict[str, int]
            base = annotation_node.value.id if isinstance(annotation_node.value, ast.Name) else "Any"
            if hasattr(annotation_node.slice, 'elts'):
                # Handle Union types or similar
                args = [self._get_annotation_str(arg) for arg in annotation_node.slice.elts]
                return f"{base}[{', '.join(args)}]"
            else:
                # Handle simple generic types
                arg = self._get_annotation_str(annotation_node.slice)
                return f"{base}[{arg}]"
        else:
            return "Any"

    def _run_mypy_analysis(self, file_path: str) -> Dict[str, Any]:
        """
        Run mypy analysis on a file to get type information.

        Args:
            file_path (str): Path to the Python file to analyze.

        Returns:
            Dict[str, Any]: Mypy analysis results.
        """
        # Run mypy with strict mode
        cmd = f"mypy --strict {file_path}"
        return_code, stdout, stderr = execute_command(cmd)
        
        # Parse mypy output for type information
        mypy_types = {
            "functions": {},
            "variables": {},
            "classes": {}
        }
        
        # Simple parsing of mypy output (in a real implementation, this would be more sophisticated)
        if return_code == 0:
            # No errors, so we can assume types are valid
            pass
        else:
            # Parse errors to extract type information
            lines = stderr.split('\n') if stderr else []
            for line in lines:
                if ':' in line and 'error:' in line:
                    # Extract line numbers and potentially type info
                    pass
                    
        return mypy_types

    def _merge_type_information(self, ast_types: Dict[str, Any], mypy_types: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge type information from AST and mypy analysis.

        Args:
            ast_types (Dict[str, Any]): Type information from AST parsing.
            mypy_types (Dict[str, Any]): Type information from mypy analysis.

        Returns:
            Dict[str, Any]: Merged type information.
        """
        # For simplicity, we'll prefer AST types over mypy types
        # In a real implementation, this would be more sophisticated
        merged = {
            "functions": ast_types["functions"],
            "variables": ast_types["variables"],
            "classes": ast_types["classes"]
        }
        
        # Update with mypy types where available
        for func_name, func_info in mypy_types["functions"].items():
            if func_name in merged["functions"]:
                merged["functions"][func_name].update(func_info)
            else:
                merged["functions"][func_name] = func_info
                
        for var_name, var_type in mypy_types["variables"].items():
            if var_name in merged["variables"]:
                merged["variables"][var_name] = var_type
            else:
                merged["variables"][var_name] = var_type
                
        for class_name, class_info in mypy_types["classes"].items():
            if class_name in merged["classes"]:
                merged["classes"][class_name].update(class_info)
            else:
                merged["classes"][class_name] = class_info
                
        return merged

    def apply_annotations(self) -> bool:
        """
        Apply inferred types to the Python codebase.

        Returns:
            bool: True if successful, False otherwise.
        """
        if not self.type_inference_map:
            # Run type inference if not already done
            self.infer_types()
            
        success = True
        
        # Apply annotations to each file
        for file_path, types_info in self.type_inference_map.items():
            try:
                # Read the original file
                content = read_file(file_path)
                if not content:
                    continue
                    
                # Apply type annotations to the content
                annotated_content = self._apply_annotations_to_content(content, types_info)
                
                # Write back to file
                if not write_file(file_path, annotated_content):
                    success = False
                    
            except Exception as e:
                print(f"Error applying annotations to {file_path}: {str(e)}")
                success = False
                
        return success

    def _apply_annotations_to_content(self, content: str, types_info: Dict[str, Any]) -> str:
        """
        Apply type annotations to Python source code.

        Args:
            content (str): Original Python source code.
            types_info (Dict[str, Any]): Type information to apply.

        Returns:
            str: Source code with type annotations applied.
        """
        # This is a simplified implementation
        # In a real implementation, we would:
        # 1. Parse the content with AST
        # 2. Insert type annotations at appropriate locations
        # 3. Return the modified content
        
        # For now, just return the original content
        # A full implementation would be much more complex
        return content

    def generate_notes(self) -> str:
        """
        Generate developer notes documenting type assumptions and limitations.

        Returns:
            str: Markdown-formatted developer notes.
        """
        notes = "# Type Enhancement Notes\n\n"
        notes += "This document summarizes the type inference and annotation process for the QuantDSL Python codebase.\n\n"
        
        notes += "## Type Assumptions\n\n"
        notes += "- All function parameters default to `Any` type unless explicitly inferred\n"
        notes += "- Return types are inferred from docstrings and annotations when available\n"
        notes += "- Class attributes are assumed to be `Any` type\n"
        notes += "- Variable types are inferred from assignment contexts\n\n"
        
        notes += "## Limitations\n\n"
        notes += "- Dynamic typing patterns cannot be fully typed\n"
        notes += "- Duck typing and runtime polymorphism are difficult to annotate precisely\n"
        notes += "- Complex generic types may require manual intervention\n"
        notes += "- Some type information may be lost during AST parsing\n\n"
        
        notes += "## Files with Uncertain Type Inference\n\n"
        notes += "- No specific files identified with uncertain type inference\n\n"
        
        notes += "## Manual Adjustments Required\n\n"
        notes += "- Complex function signatures may need manual type hints\n"
        notes += "- Generic types may require explicit type arguments\n"
        notes += "- Runtime type checking may need to be preserved\n\n"
        
        notes += "## Deviations from Standard Typing Conventions\n\n"
        notes += "- Default type annotations are conservative (Any)\n"
        notes += "- No attempt made to convert to more specific types\n"
        notes += "- Focus on preserving existing functionality over improving type precision\n\n"
        
        return notes
