# QuantDSL: Python to Rust Translation Workflow

## Overview

This project implements an automated workflow for translating the QuantDSL Python codebase to Rust using LLM-assisted code generation. QuantDSL is a domain-specific language for quantitative financial modeling that enables financial analysts to describe complex scenarios (like interest rate swaps) in a high-level, human-readable format.

The workflow leverages HuggingFace models (specifically `Qwen/Qwen3-Coder-30B-A3B-Instruct` via Nebius provider) to assist with error diagnosis, type inference, import mapping, and translation strategy development.

## Project Architecture

The QuantDSL translation workflow consists of four main phases:

### 1. Context Preparation (Step 1)
- **Script:** `codes/0_quantdsl_prepare.py`
- **Purpose:** Converts the markdown context file (`data_context/quantDSL.md`) into structured JSON format
- **Output:** `outputs/QuantDSL/quantdsl_context.json`

### 2. Planning Phase (Step 2)
- **Script:** `codes/1_planning_hf.py` → `codes/1.1_extract_config.py`
- **Purpose:** Develops a comprehensive translation strategy and architecture design
- **Output:**
  - `outputs/QuantDSL/planning_artifacts/` (overall plan, architecture, logic design)
  - `outputs/QuantDSL_repo/config.yaml` (project configuration)

### 3. Analysis Phase (Step 3)
- **Script:** `codes/2_analyzing_hf.py`
- **Purpose:** Performs detailed logic analysis for all 8 target modules, including type inference and import mapping requirements
- **Output:** `outputs/QuantDSL/analyzing_artifacts/` (detailed analysis for each module)

### 4. Code Generation Phase (Step 4)
- **Script:** `codes/3_coding_hf.py`
- **Purpose:** Generates complete Python implementation for the translation framework
- **Output:** `outputs/QuantDSL_repo/` (fully implemented modules)

## Generated Modules

The workflow generates 8 Python modules implementing the translation framework:

| Module | Purpose | Key Features |
|--------|---------|--------------|
| `utils.py` | File I/O and command utilities | Safe file operations, subprocess execution |
| `error_diagnosis.py` | Test execution & error analysis | Runs unittest suite, captures stack traces |
| `type_enhancer.py` | LLM-assisted type inference | Adds type annotations using Qwen3-Coder |
| `import_mapper.py` | Python→Rust import mapping | Heuristic-based mapping to Rust crates |
| `rust_translator.py` | Core translation logic | AST-based translation with PyO3 integration |
| `swap_scenario.py` | Financial scenario validation | Compares Python vs Rust swap calculations |
| `debugger.py` | LLM-assisted debugging | Iterative patching based on error analysis |
| `main.py` | Pipeline orchestration | Coordinates all phases of translation |

## Quick Start

### Prerequisites

```bash
# Install dependencies
pip install openai transformers huggingface_hub tiktoken

# Set up HuggingFace token
export HF_TOKEN="your_huggingface_token"
```

### Running the Workflow

```bash
cd scripts
bash run_quantdsl_hf.sh
```

### Configuration

Edit `scripts/run_quantdsl_hf.sh` to customize the workflow:

```bash
# Model configuration
HF_MODEL="Qwen/Qwen3-Coder-30B-A3B-Instruct"
HF_PROVIDER="nebius"  # or "featherless-ai", etc.
TEMPERATURE=0.1
TOP_P=0.8

# Project configuration
PAPER_NAME="QuantDSL"
CONTEXT_PATH="../data_context/quantDSL.md"
OUTPUT_DIR="../outputs/QuantDSL"
OUTPUT_REPO_DIR="../outputs/QuantDSL_repo"
```

## Output Structure

```
outputs/QuantDSL/
├── quantdsl_context.json               # Prepared context (Step 1)
├── planning_artifacts/                 # Translation strategy (Step 2)
│   ├── 1.1_overall_plan.txt           # Comprehensive reproduction plan
│   ├── 1.2_arch_design.txt            # Architecture design
│   ├── 1.3_logic_design.txt           # Logic design
│   └── 1.4_config.yaml                # Configuration template
├── planning_config.yaml                # Extracted configuration
├── analyzing_artifacts/                # Logic analysis (Step 3)
│   ├── utils.py_simple_analysis.txt
│   ├── error_diagnosis.py_simple_analysis.txt
│   ├── type_enhancer.py_simple_analysis.txt
│   ├── import_mapper.py_simple_analysis.txt
│   ├── rust_translator.py_simple_analysis.txt
│   ├── swap_scenario.py_simple_analysis.txt
│   ├── debugger.py_simple_analysis.txt
│   └── main.py_simple_analysis.txt
├── coding_artifacts/                   # Generated code docs (Step 4)
│   ├── utils.py_coding.txt
│   ├── error_diagnosis.py_coding.txt
│   └── [... other modules]
├── *_response.json                     # LLM responses for each module
└── *_trajectories.json                 # Generation trajectories

outputs/QuantDSL_repo/                  # Final implementation
├── config.yaml                         # Project configuration
├── utils.py                            # File I/O utilities
├── error_diagnosis.py                  # Test execution & error analysis
├── type_enhancer.py                    # LLM-assisted type inference
├── import_mapper.py                    # Python→Rust import mapping
├── rust_translator.py                  # Core translation logic
├── swap_scenario.py                    # Scenario validation
├── debugger.py                         # LLM-assisted debugging
└── main.py                             # Pipeline orchestration
```

## Translation Workflow Details

### Phase 1: Context Preparation
- Reads the project specification from `data_context/quantDSL.md`
- Extracts key requirements:
  - Error diagnosis and resolution
  - Type enhancement using LLMs
  - Python-to-Rust mapping strategy (RustPython, PyO3, PytoMany)
  - Module import analysis using `inspect`
  - Scenario execution and debugging
- Converts to structured JSON for downstream processing

### Phase 2: Planning
- Develops comprehensive reproduction plan
- Designs architecture for translation framework
- Plans module structure (8 modules)
- Defines configuration schema
- **Key Deliverables:**
  - Overall translation strategy
  - Architecture design (PyO3 hybrid model)
  - Module responsibilities
  - Integration points

### Phase 3: Analysis
- Performs detailed logic analysis for each module
- Identifies implementation requirements
- Analyzes dependencies and interactions
- Documents type inference strategies
- **Key Deliverables:**
  - Per-module analysis documents
  - Type annotation requirements
  - Import mapping heuristics
  - Integration considerations

### Phase 4: Code Generation
- Generates complete Python implementations
- Includes comprehensive docstrings
- Implements error handling
- Adds type annotations
- Integrates with HuggingFace InferenceClient
- **Key Deliverables:**
  - 8 fully implemented modules
  - Configuration file
  - Runnable translation pipeline

## Key Features

### 1. Error Diagnosis & Resolution
- Runs Python unittest suite on QuantDSL codebase
- Captures detailed error messages and stack traces
- Uses LLM to analyze and suggest fixes
- Iteratively patches and validates corrections

### 2. Type Enhancement
- Static analysis using `mypy`, `pyright`
- LLM-assisted type inference for complex cases
- Documents type assumptions and limitations
- Generates type-annotated codebase

### 3. Import Mapping
- Uses Python's `inspect` and `ast` modules
- Develops heuristics for Python→Rust mapping:
  - Standard library: `os` → `std::fs`, `sys` → `std::env`
  - NumPy: `numpy` → `ndarray`, `nalgebra`
  - Custom modules: Internal Rust modules
- Visualizes dependency graph using `networkx`

### 4. Translation Strategy
- Evaluates RustPython, PyO3, PytoMany
- **Recommended Approach:** PyO3 hybrid model
  - Native Rust for core logic
  - PyO3 bindings for Python dependencies
  - FFI boundaries clearly defined
- Maintains functional equivalence with Python

### 5. Scenario Validation
- Executes interest rate swap scenario
- Compares outputs between Python and Rust
- Validates numerical consistency (tolerance: 1e-10)
- Documents discrepancies for iterative refinement

### 6. LLM-Assisted Debugging
- Feeds error traces to Qwen3-Coder
- Iteratively patches Rust implementation
- Validates fixes against Python baseline
- Documents reasoning and resolution steps

## Project Objectives

1. **Error Diagnosis & Resolution** - Run Python tests and identify DSL implementation errors
2. **Type Enhancement** - Add LLM-inferred type annotations to all functions and classes
3. **Python-to-Rust Translation** - Evaluate tools (RustPython, PyO3, PytoMany) and implement translation strategy
4. **Module Import Analysis** - Map Python imports to Rust crate equivalents
5. **Scenario Validation** - Execute and compare interest rate swap calculations across both implementations

## Evaluation Criteria

| Criterion | Implementation |
|-----------|----------------|
| **Functionality & Accuracy** | Rust and Python produce equivalent outputs for financial scenarios |
| **Code Quality & Design** | Follows Rust best practices, modular architecture, clean separation |
| **Documentation & Type Annotation** | Comprehensive developer notes, type annotations, user guides |
| **Innovation & Problem Solving** | Creative use of LLMs for debugging, novel mapping strategies |

## Target Metrics

- **Test Coverage:** 95%
- **Numerical Consistency:** 100% (within tolerance)
- **Performance Improvement:** Rust vs Python benchmarks
- **Safety Guarantees:** Memory safety, zero-cost abstractions

## Environment Configuration

### Python Environment
- Version: 3.13
- Testing Framework: `unittest`
- Test Command: `python -m unittest discover quantdsl.tests -v`
- Type Checking: `mypy`, `pyright`

### Rust Environment
- Version: 1.60+
- Integration Tool: PyO3
- Target Architecture: x86_64

### HuggingFace Configuration
- Model: `Qwen/Qwen3-Coder-30B-A3B-Instruct`
- Provider: Nebius
- Temperature: 0.1
- Top-P: 0.8

## Repository Structure

```
Paper2Code/
├── scripts/
│   └── run_quantdsl_hf.sh          # Main workflow script
├── codes/
│   ├── 0_quantdsl_prepare.py       # Context preparation
│   ├── 1_planning_hf.py            # Planning phase
│   ├── 1.1_extract_config.py       # Config extraction
│   ├── 2_analyzing_hf.py           # Analysis phase
│   └── 3_coding_hf.py              # Code generation phase
├── data_context/
│   └── quantDSL.md                 # Project specification
├── outputs/
│   ├── QuantDSL/                   # Intermediate artifacts
│   └── QuantDSL_repo/              # Final implementation
└── presentations/
    └── [diagrams]                  # Workflow visualizations
```

## Workflow Diagram

See `presentations/quantdsl_workflow.dot` for a complete visual representation of the translation workflow.

## Timeline Estimation

| Phase | Duration | Tasks |
|-------|----------|-------|
| Phase 1: Context Preparation | ~1 minute | Convert markdown to JSON |
| Phase 2: Planning | ~3-5 minutes | Generate strategy, architecture, config |
| Phase 3: Analysis | ~8-12 minutes | Analyze all 8 modules in detail |
| Phase 4: Code Generation | ~10-15 minutes | Generate complete implementations |
| **Total** | **~25-35 minutes** | **Full workflow execution** |

## Troubleshooting

### HuggingFace Authentication
```bash
# Ensure HF_TOKEN is set
echo "HF_TOKEN set: ${HF_TOKEN:0:10}..."

# Test authentication
python -c "from huggingface_hub import InferenceClient; print('Auth OK')"
```

### Model Provider Issues
If Nebius is unavailable, try alternative providers:
```bash
HF_PROVIDER="featherless-ai"
# or
HF_PROVIDER="together"
```

### Rate Limiting
If you encounter rate limits, adjust temperature and top-p:
```bash
TEMPERATURE=0.2
TOP_P=0.9
```

## References

- **QuantDSL Repository:** [https://github.com/ArnabKar/quantdsl](https://github.com/ArnabKar/quantdsl)
- **Project Specification:** `data_context/quantDSL.md`
- **HuggingFace Integration:** See main `README.md` section "Using HuggingFace Inference Endpoints"
- **PyO3 Documentation:** [https://pyo3.rs](https://pyo3.rs)
- **RustPython:** [https://github.com/RustPython/RustPython](https://github.com/RustPython/RustPython)

## Future Enhancements

- [ ] Add Rust code generation from analyzed Python modules
- [ ] Implement automated test suite comparison
- [ ] Generate performance benchmarks (Python vs Rust)
- [ ] Add support for additional financial scenarios
- [ ] Integrate with CI/CD pipeline
- [ ] Docker containerization for reproducible builds

## License

This project follows the licensing terms of the main Paper2Code repository.

## Contributing

Contributions are welcome! Please see the main repository's contributing guidelines.

---

**Generated using PaperCoder workflow with HuggingFace InferenceClient**
