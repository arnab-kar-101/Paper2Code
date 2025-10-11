"""
Prepare QuantDSL context for HuggingFace workflow.
Converts the markdown specification into a JSON format compatible with the Paper2Code pipeline.
"""

import json
import argparse
import os

def convert_markdown_to_json(markdown_path: str) -> dict:
    """
    Convert QuantDSL markdown specification to JSON format.

    Args:
        markdown_path: Path to the quantDSL.md file

    Returns:
        Dictionary with structured content for LLM processing
    """
    with open(markdown_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Create a structured JSON that mimics paper format
    json_structure = {
        "paper_id": "quantdsl",
        "metadata": {
            "title": "QuantDSL: Python to Rust Translation Project",
            "abstract": "A project to translate the QuantDSL Python codebase to Rust, including error diagnosis, type enhancement, and scenario validation for financial modeling."
        },
        "pdf_parse": {
            "body_text": [
                {
                    "text": content,
                    "section": "full_specification"
                }
            ]
        },
        "full_text": content
    }

    return json_structure

def main():
    parser = argparse.ArgumentParser(description="Prepare QuantDSL context for HuggingFace workflow")
    parser.add_argument('--context_path', type=str, required=True, help='Path to quantDSL.md')
    parser.add_argument('--output_dir', type=str, required=True, help='Output directory')

    args = parser.parse_args()

    # Ensure output directory exists
    os.makedirs(args.output_dir, exist_ok=True)

    # Convert markdown to JSON
    json_data = convert_markdown_to_json(args.context_path)

    # Save to output directory
    output_path = os.path.join(args.output_dir, 'quantdsl_context.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, indent=2)

    print(f"[SAVED] {output_path}")
    print(f"Context prepared: {len(json_data['full_text'])} characters")

if __name__ == "__main__":
    main()
