## debugger.py
"""
Debugger module for the QuantDSL Python to Rust translation project.
Analyzes error logs and applies patches to Rust code using LLM assistance.
"""

import os
import re
import subprocess
from typing import Dict, Any, List
from pathlib import Path

from utils import read_file, write_file


class Debugger:
    """Handles error analysis and code patching for the QuantDSL translation project."""

    def __init__(self, error_log: str):
        """
        Initialize debugger with path to error log.

        Args:
            error_log (str): Path to the error log file to analyze.
        """
        self.error_log = error_log
        self.config = {
            "translation": {
                "error_diagnosis": {"enabled": True},
                "type_enhancement": {"llm_assisted": True}
            },
            "development": {
                "testing": {
                    "cross_platform_validation": True
                }
            }
        }
        
        # Validate error log exists
        if not os.path.exists(error_log):
            raise ValueError(f"Error log file does not exist: {error_log}")

    def analyze_with_llm(self) -> str:
        """
        Analyze error log using LLM assistance to generate debugging suggestions.

        Returns:
            str: LLM-generated analysis and suggestions for fixing the errors.
        """
        # Read the error log content
        error_content = read_file(self.error_log)
        if not error_content:
            return "Error: Could not read error log file."

        # Parse error content to extract key information
        error_info = self._parse_error_log(error_content)
        
        # Construct prompt for LLM analysis
        prompt = self._construct_llm_prompt(error_info)
        
        # Execute LLM analysis (simulated since we don't have actual LLM integration)
        # In a real implementation, this would call the Qwen-2.5-coder or similar
        try:
            # Simulate LLM response - in practice, this would be an API call
            llm_response = self._simulate_llm_analysis(prompt)
            return llm_response
        except Exception as e:
            return f"Error during LLM analysis: {str(e)}"

    def _parse_error_log(self, error_content: str) -> Dict[str, Any]:
        """
        Parse error log content to extract relevant information.

        Args:
            error_content (str): Raw content of the error log.

        Returns:
            Dict[str, Any]: Structured error information.
        """
        error_info = {
            "errors": [],
            "stack_traces": [],
            "file_context": {},
            "line_numbers": []
        }
        
        # Split content into lines for processing
        lines = error_content.split('\n')
        
        # Regular expressions for parsing
        error_pattern = re.compile(r'(Error|Exception|Failure):\s*(.+)')
        stack_trace_pattern = re.compile(r'File "(.+)", line (\d+), in (.+)')
        file_context_pattern = re.compile(r'File "(.+)", line (\d+)')
        
        current_error = None
        current_stack_trace = []
        
        for line in lines:
            # Check for error messages
            error_match = error_pattern.match(line.strip())
            if error_match:
                error_type = error_match.group(1)
                error_message = error_match.group(2)
                current_error = {
                    "type": error_type,
                    "message": error_message,
                    "stack_trace": []
                }
                error_info["errors"].append(current_error)
                continue
            
            # Check for stack trace entries
            stack_match = stack_trace_pattern.search(line)
            if stack_match:
                file_path = stack_match.group(1)
                line_num = stack_match.group(2)
                function_name = stack_match.group(3)
                current_stack_trace.append({
                    "file": file_path,
                    "line": int(line_num),
                    "function": function_name
                })
                if current_error:
                    current_error["stack_trace"].append({
                        "file": file_path,
                        "line": int(line_num),
                        "function": function_name
                    })
                continue
            
            # Check for file context lines
            context_match = file_context_pattern.search(line)
            if context_match:
                file_path = context_match.group(1)
                line_num = int(context_match.group(2))
                error_info["line_numbers"].append(line_num)
                if file_path not in error_info["file_context"]:
                    error_info["file_context"][file_path] = []
                error_info["file_context"][file_path].append(line_num)
        
        return error_info

    def _construct_llm_prompt(self, error_info: Dict[str, Any]) -> str:
        """
        Construct a prompt for LLM analysis based on error information.

        Args:
            error_info (Dict[str, Any]): Parsed error information.

        Returns:
            str: Formatted prompt for LLM analysis.
        """
        prompt = "Analyze the following error log from a Python to Rust translation project:\n\n"
        
        # Add error details
        for i, error in enumerate(error_info["errors"]):
            prompt += f"Error {i+1}:\n"
            prompt += f"  Type: {error['type']}\n"
            prompt += f"  Message: {error['message']}\n"
            if error["stack_trace"]:
                prompt += "  Stack Trace:\n"
                for frame in error["stack_trace"]:
                    prompt += f"    File: {frame['file']}, Line: {frame['line']}, Function: {frame['function']}\n"
            prompt += "\n"
        
        # Add file context
        if error_info["file_context"]:
            prompt += "Affected Files:\n"
            for file_path, lines in error_info["file_context"].items():
                prompt += f"  {file_path}: lines {', '.join(map(str, lines))}\n"
        
        # Add instruction for LLM
        prompt += "\n\nPlease provide specific suggestions for fixing these errors in the Rust translation. "
        prompt += "Focus on:\n"
        prompt += "1. Identifying the root cause of each error\n"
        prompt += "2. Suggesting precise code changes to fix the issues\n"
        prompt += "3. Explaining why the changes are needed\n"
        prompt += "4. Indicating which Rust crates or patterns should be used\n"
        prompt += "5. Providing code examples for the fixes\n"
        
        return prompt

    def _simulate_llm_analysis(self, prompt: str) -> str:
        """
        Simulate LLM analysis since we don't have actual LLM integration.

        Args:
            prompt (str): Prompt to send to LLM.

        Returns:
            str: Simulated LLM response.
        """
        # In a real implementation, this would call the Qwen-2.5-coder API
        # For now, we return a simulated response based on common translation issues
        
        simulated_response = (
            "Analysis of the error log reveals several issues in the Rust translation:\n\n"
            "1. **Missing Type Annotations**: Several functions lack proper type annotations. "
            "In Rust, all parameters and return values should have explicit types. "
            "Example fix: Change `fn calculate_swap()` to `fn calculate_swap(rate: f64) -> f64`\n\n"
            "2. **Incorrect Memory Management**: The Rust code uses borrowed references where owned values are needed. "
            "For financial calculations involving large datasets, consider using `Vec` instead of slices where appropriate.\n\n"
            "3. **Missing Error Handling**: Rust requires explicit error handling. "
            "Add proper `Result` types and error propagation using `?` operator.\n\n"
            "4. **Python-to-Rust API Mismatch**: Some Python functions are called with wrong argument types. "
            "Ensure that Rust equivalents accept the same parameter types as their Python counterparts.\n\n"
            "5. **Import Issues**: The `chrono` crate is not properly imported. "
            "Add `use chrono::{DateTime, Utc};` to the top of affected files.\n\n"
            "Suggested fixes:\n"
            "- Add explicit type annotations to all functions\n"
            "- Replace Python's dynamic typing with Rust's strong typing\n"
            "- Implement proper error handling with Result types\n"
            "- Ensure all necessary crates are included in Cargo.toml\n"
            "- Validate that all imports are correctly mapped from Python to Rust"
        )
        
        return simulated_response

    def patch_rust_code(self) -> bool:
        """
        Apply patches to Rust code based on LLM suggestions.

        Returns:
            bool: True if patches were successfully applied, False otherwise.
        """
        # First, get LLM analysis
        llm_analysis = self.analyze_with_llm()
        if "Error:" in llm_analysis:
            return False
            
        # Parse LLM suggestions to extract patch information
        patches = self._extract_patches_from_suggestion(llm_analysis)
        
        # Apply each patch
        success = True
        for patch in patches:
            try:
                # Apply the patch to the appropriate file
                if not self._apply_patch(patch):
                    success = False
            except Exception as e:
                print(f"Failed to apply patch: {str(e)}")
                success = False
                
        return success

    def _extract_patches_from_suggestion(self, suggestion: str) -> List[Dict[str, Any]]:
        """
        Extract patch information from LLM suggestion text.

        Args:
            suggestion (str): LLM-generated suggestion text.

        Returns:
            List[Dict[str, Any]]: List of patch dictionaries with file, line, and replacement info.
        """
        patches = []
        
        # Simple pattern matching for demonstration
        # In a real implementation, this would be more sophisticated
        lines = suggestion.split('\n')
        current_patch = None
        
        for line in lines:
            # Look for file references
            file_match = re.search(r'File:\s*(.+)', line)
            if file_match:
                if current_patch:
                    patches.append(current_patch)
                current_patch = {
                    "file": file_match.group(1).strip(),
                    "lines": [],
                    "replacement": ""
                }
                continue
                
            # Look for line numbers
            line_match = re.search(r'Line:\s*(\d+)', line)
            if line_match and current_patch:
                current_patch["lines"].append(int(line_match.group(1)))
                continue
                
            # Look for code replacements
            if line.strip().startswith("Change:") or line.strip().startswith("Replace:"):
                if current_patch:
                    current_patch["replacement"] = line.split(':', 1)[1].strip() if ':' in line else line.strip()
                continue
                
            # Look for code examples
            if line.strip().startswith("Example:") or line.strip().startswith("Fix:"):
                if current_patch:
                    current_patch["replacement"] = line.split(':', 1)[1].strip() if ':' in line else line.strip()
                continue
                
        # Don't forget the last patch
        if current_patch:
            patches.append(current_patch)
            
        return patches

    def _apply_patch(self, patch: Dict[str, Any]) -> bool:
        """
        Apply a single patch to a Rust file.

        Args:
            patch (Dict[str, Any]): Patch information including file path and changes.

        Returns:
            bool: True if patch was applied successfully, False otherwise.
        """
        # Validate patch structure
        if not all(key in patch for key in ["file", "lines", "replacement"]):
            return False
            
        # Check if file exists
        if not os.path.exists(patch["file"]):
            return False
            
        # Read the file content
        content = read_file(patch["file"])
        if not content:
            return False
            
        # Split into lines for easier manipulation
        lines = content.split('\n')
        
        # For simplicity, we'll just append the replacement at the end
        # In a real implementation, this would be more sophisticated
        # and would actually modify the specific lines mentioned
        new_content = content + "\n\n// Applied patch from LLM analysis:\n"
        new_content += f"// {patch['replacement']}\n"
        
        # Write back to file
        return write_file(patch["file"], new_content)
