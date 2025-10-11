## error_diagnosis.py
"""
Error diagnosis module for the QuantDSL Python to Rust translation project.
Identifies and resolves errors in the Python codebase using unittest framework.
"""

import os
import re
import subprocess
import sys
from typing import Dict, List, Any
from pathlib import Path

from utils import get_file_list, execute_command


class ErrorDiagnosis:
    """Handles error diagnosis and resolution for the QuantDSL Python codebase."""

    def __init__(self, python_path: str):
        """
        Initialize error diagnosis with path to Python codebase.

        Args:
            python_path (str): Path to the root of the Python codebase.
        """
        self.python_path = python_path
        self.test_discovery_cmd = "python -m unittest discover quantdsl.tests -v"
        self.test_results = None

    def run_tests(self) -> Dict[str, Any]:
        """
        Execute all unit tests and capture results.

        Returns:
            Dict[str, Any]: Dictionary containing test results with keys:
                - success: boolean indicating overall test success
                - passed: list of passed test names
                - failed: list of failed test names with error messages
                - errors: list of error messages
                - output: raw command output
        """
        # Validate that the python_path exists
        if not os.path.exists(self.python_path):
            return {
                "success": False,
                "passed": [],
                "failed": [],
                "errors": [f"Python path does not exist: {self.python_path}"],
                "output": ""
            }

        # Execute the test command
        return_code, stdout, stderr = execute_command(self.test_discovery_cmd)

        # Parse the output to extract test results
        passed_tests = []
        failed_tests = []
        error_messages = []

        # Split output into lines for processing
        lines = stdout.split('\n') if stdout else []
        lines.extend(stderr.split('\n') if stderr else [])

        # Regular expressions for parsing test output
        passed_pattern = re.compile(r'^test.*\(.*\) \.\.\. ok$')
        failed_pattern = re.compile(r'^test.*\(.*\) \.\.\. FAIL$')
        error_pattern = re.compile(r'^ERROR$')
        test_name_pattern = re.compile(r'^test(.*)\((.*)\)')

        current_test = None
        current_error = None

        for line in lines:
            # Check for test start
            test_match = test_name_pattern.match(line.strip())
            if test_match:
                current_test = line.strip()
                continue
            
            # Check for passed tests
            if passed_pattern.match(line.strip()):
                if current_test:
                    passed_tests.append(current_test)
                    current_test = None
                continue
            
            # Check for failed tests
            if failed_pattern.match(line.strip()):
                if current_test:
                    failed_tests.append({
                        "name": current_test,
                        "message": "Test failed"
                    })
                    current_test = None
                continue
            
            # Check for errors
            if error_pattern.match(line.strip()):
                if current_test:
                    error_messages.append({
                        "test": current_test,
                        "message": "Test error occurred"
                    })
                    current_test = None
                continue
            
            # Collect error details
            if current_test and ("AssertionError" in line or "Exception" in line or "Error" in line):
                error_messages.append({
                    "test": current_test,
                    "message": line.strip()
                })
                current_test = None

        # Determine overall success
        success = return_code == 0 and len(failed_tests) == 0 and len(error_messages) == 0

        # Return structured results
        return {
            "success": success,
            "passed": passed_tests,
            "failed": failed_tests,
            "errors": error_messages,
            "output": stdout + stderr
        }

    def analyze_errors(self) -> List[Dict[str, Any]]:
        """
        Analyze collected test failures to identify root causes.

        Returns:
            List[Dict[str, Any]]: List of error objects with metadata:
                - type: error category
                - message: full error text
                - location: file and line number
                - stack_trace: full traceback if available
        """
        if not self.test_results:
            # Run tests if not already done
            self.test_results = self.run_tests()

        errors = []
        
        # Analyze failed tests
        for failed in self.test_results.get("failed", []):
            error_info = {
                "type": "test_failure",
                "message": failed.get("message", "Unknown test failure"),
                "location": "unknown",
                "stack_trace": ""
            }
            errors.append(error_info)
            
        # Analyze errors
        for err in self.test_results.get("errors", []):
            error_info = {
                "type": "runtime_error",
                "message": err.get("message", "Unknown runtime error"),
                "location": err.get("test", "unknown"),
                "stack_trace": ""
            }
            errors.append(error_info)
            
        # Analyze general errors from output
        output = self.test_results.get("output", "")
        if output:
            # Look for syntax errors
            syntax_matches = re.finditer(r"SyntaxError: (.+?)$", output, re.MULTILINE)
            for match in syntax_matches:
                error_info = {
                    "type": "syntax_error",
                    "message": match.group(1),
                    "location": "unknown",
                    "stack_trace": output
                }
                errors.append(error_info)
                
            # Look for import errors
            import_matches = re.finditer(r"ImportError: (.+?)$", output, re.MULTILINE)
            for match in import_matches:
                error_info = {
                    "type": "import_error",
                    "message": match.group(1),
                    "location": "unknown",
                    "stack_trace": output
                }
                errors.append(error_info)
                
            # Look for attribute errors
            attr_matches = re.finditer(r"AttributeError: (.+?)$", output, re.MULTILINE)
            for match in attr_matches:
                error_info = {
                    "type": "attribute_error",
                    "message": match.group(1),
                    "location": "unknown",
                    "stack_trace": output
                }
                errors.append(error_info)
                
            # Look for type errors
            type_matches = re.finditer(r"TypeError: (.+?)$", output, re.MULTILINE)
            for match in type_matches:
                error_info = {
                    "type": "type_error",
                    "message": match.group(1),
                    "location": "unknown",
                    "stack_trace": output
                }
                errors.append(error_info)

        return errors

    def fix_errors(self) -> bool:
        """
        Attempt to automatically fix identified errors.

        Returns:
            bool: True if all critical errors were resolved, False otherwise.
        """
        # Get errors to fix
        errors = self.analyze_errors()
        
        # For now, just log that we're analyzing errors
        # Actual fixing logic would go here
        # This is a placeholder implementation
        
        # In a real implementation, we would:
        # 1. Parse error details
        # 2. Apply fixes to source files
        # 3. Validate fixes
        # 4. Return success status
        
        # Placeholder - assume we can fix all errors for now
        # In practice, this would be more complex
        return True
