# Paper2Code - Complete Codebase Explanation

## Visualizations

This folder contains comprehensive documentation and visualizations of the Paper2Code system:

- **README.md** (this file) - Complete textual explanation
- **HUGGINGFACE_INTEGRATION.md** - HuggingFace backend integration guide
- **data_flow.dot** - Data flow diagram showing how data moves through the system
- **module_design.dot** - Module architecture and dependencies
- **execution_pipeline.dot** - Execution flow and pipeline stages
- **agent_interaction.dot** - Agent communication and interaction patterns

### Viewing the Diagrams

To render the `.dot` files as images:

```bash
# Install graphviz
# macOS: brew install graphviz
# Ubuntu: sudo apt-get install graphviz

# Render diagrams as PNG
dot -Tpng data_flow.dot -o data_flow.png
dot -Tpng module_design.dot -o module_design.png
dot -Tpng execution_pipeline.dot -o execution_pipeline.png
dot -Tpng agent_interaction.dot -o agent_interaction.png

# Or as SVG (scalable)
dot -Tsvg data_flow.dot -o data_flow.svg
dot -Tsvg module_design.dot -o module_design.svg
dot -Tsvg execution_pipeline.dot -o execution_pipeline.svg
dot -Tsvg agent_interaction.dot -o agent_interaction.svg
```

---

## **Overview**
Paper2Code (PaperCoder) is a multi-agent LLM system that automatically generates code from scientific papers in machine learning. It takes a research paper (PDF or LaTeX) as input and produces a complete, executable code repository that reproduces the paper's methodology.

## **Three-Stage Pipeline**

The system follows a sequential three-stage approach:

### **Stage 1: Planning** (`1_planning.py`)
**Purpose:** Creates a comprehensive implementation plan from the paper

**Process:**
1. **Overall Plan** - Analyzes paper methodology and experiments
2. **Architecture Design** - Defines:
   - Implementation approach
   - File list (e.g., main.py, model.py, trainer.py)
   - Data structures/interfaces (mermaid diagrams)
   - Program call flow (sequence diagrams)
3. **Logic Design** - Breaks down into:
   - Required packages
   - Logic analysis (dependencies between files)
   - Task list (prioritized by dependencies)
4. **Configuration Generation** - Extracts training parameters (learning rate, batch size, epochs) into `config.yaml`

**Output Files:**
- `planning_response.json` - Raw LLM responses
- `planning_trajectories.json` - Conversation history
- `planning_config.yaml` - Configuration file

### **Stage 1.1: Config Extraction** (`1.1_extract_config.py`)
**Purpose:** Extracts the YAML config from planning trajectories and saves artifacts

**Output:**
- `planning_config.yaml` - Extracted configuration
- `planning_artifacts/` - Human-readable plan summaries

### **Stage 2: Analysis** (`2_analyzing.py`)
**Purpose:** Performs detailed logic analysis for each file to be implemented

**Process:**
- Iterates through each file in the task list
- For each file, sends context (paper + plan + design + config) to LLM
- Receives detailed logic analysis explaining what the file should do
- This analysis bridges the gap between high-level plan and actual code

**Output Files:**
- `{filename}_simple_analysis_response.json` - Analysis for each file
- `analyzing_artifacts/` - Text files with analysis

### **Stage 3: Coding** (`3_coding.py`)
**Purpose:** Generates actual Python code for each file

**Process:**
- Iterates through files in dependency order
- For each file:
  - Provides: paper, plan, design, config, previously written files, and detailed analysis
  - LLM generates complete Python code
  - Extracts code from markdown code blocks
  - Saves to output repository

**Output:**
- `{paper_name}_repo/` - Complete code repository with all files
- `coding_artifacts/` - Raw LLM outputs

## **Supporting Components**

### **PDF Processing** (`0_pdf_process.py`)
- Cleans PDF JSON by removing metadata (cite_spans, ref_spans, authors, etc.)
- Reduces token usage for LLM calls

### **Utilities** (`utils.py`)
Key functions:
- `extract_planning()` - Extracts assistant responses from trajectories
- `content_to_json()` - Parses LLM JSON output (with fallback parsers)
- `extract_code_from_content()` - Extracts code from markdown blocks
- `cal_cost()` - Calculates API costs for all OpenAI models
- `print_log_cost()` - Logs usage and cost information
- `read_all_files()` - Recursively reads repository files

### **Evaluation** (`eval.py`)
Evaluates generated code quality using model-based approach:
- **Reference-free:** Evaluates against paper only
- **Reference-based:** Compares with gold repository
- Uses o3-mini-high to critique implementations and assign 1-5 scores

## **Execution Flow**

```
run.sh or run_llm.sh
  ↓
0_pdf_process.py (clean JSON)
  ↓
1_planning.py (create plan + design + task list + config)
  ↓
1.1_extract_config.py (extract config.yaml)
  ↓
2_analyzing.py (analyze each file in detail)
  ↓
3_coding.py (generate code for each file)
  ↓
{paper_name}_repo/ (final repository)
```

## **Key Features**

1. **Multi-agent Architecture:** Specialized agents for planning, analysis, and coding
2. **Iterative Context Building:** Each stage builds on previous stages
3. **Cost Tracking:** Monitors token usage and API costs throughout
4. **Flexible Input:** Supports both PDF (via JSON) and LaTeX sources
5. **Model Support:** Works with OpenAI models (o3-mini, GPT-4), open-source models via vLLM, and HuggingFace InferenceClient
6. **Reasoning Models:** Uses o3-mini with "high" reasoning effort for better quality
7. **Unified Client Interface:** Abstract LLM client factory supports multiple backends seamlessly

## **Directory Structure**
```
Paper2Code/
├── codes/              # Main implementation
├── scripts/            # Execution scripts (run.sh, run_llm.sh)
├── examples/           # Sample paper (Transformer)
├── data/               # Prompts and benchmark dataset
├── outputs/            # Generated artifacts and repositories
├── presentations/      # Documentation and explanations
└── requirements.txt    # Dependencies
```

## **How Each Stage Works Together**

The three-stage pipeline ensures high-quality code generation:

1. **Planning Stage** creates a detailed blueprint without writing code, ensuring the LLM understands the full scope
2. **Analysis Stage** provides file-specific implementation guidance, bridging abstract plans to concrete code
3. **Coding Stage** generates actual implementations with full context from previous stages

This separation of concerns allows each LLM call to focus on a specific task, improving overall code quality and reproducibility.
