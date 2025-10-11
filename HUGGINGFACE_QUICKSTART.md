# HuggingFace Integration - Quick Start

## What's New?

Paper2Code now supports **HuggingFace InferenceClient** as a third LLM backend option alongside OpenAI and vLLM!

## Quick Start

### 1. Install Dependencies

```bash
pip install --upgrade huggingface_hub
```

Or update all dependencies:

```bash
pip install -r requirements.txt
```

### 2. Set Your HuggingFace Token

```bash
export HF_TOKEN="your_huggingface_token_here"
```

### 3. Run Paper2Code

```bash
cd scripts
bash run_hf.sh
```

That's it! Paper2Code will now use HuggingFace to generate code from the Transformer paper example.

## For LaTeX Input

```bash
bash run_latex_hf.sh
```

## Configuration

Edit `scripts/run_hf.sh` to customize:

```bash
HF_MODEL="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
HF_PROVIDER="featherless-ai"
TEMPERATURE=0.1
TOP_P=0.8
```

## Choose Your Backend

Paper2Code now supports **three backends**:

### OpenAI (Recommended for production)
```bash
export OPENAI_API_KEY="sk-..."
bash run.sh
```
- ✅ Best quality (o3-mini with reasoning)
- ✅ Reliable API
- ⚠️ Costs per token

### HuggingFace (NEW - Flexible & Cost-effective)
```bash
export HF_TOKEN="hf_..."
bash run_hf.sh
```
- ✅ Access to diverse models
- ✅ Multiple provider options
- ✅ Cost flexibility
- ⚠️ Quality varies by model

### vLLM (For local/GPU inference)
```bash
bash run_llm.sh
```
- ✅ No per-token costs
- ✅ Fastest (with GPU)
- ⚠️ Requires powerful GPU
- ⚠️ Complex setup

## Architecture Overview

All backends use the same unified interface via `codes/llm_client.py`:

```python
from llm_client import create_llm_client

# Automatically selects the right client
client = create_llm_client(
    provider="huggingface",  # or "openai" or "vllm"
    api_key=os.environ["HF_TOKEN"],
    model="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
)
```

## New Files

- `codes/llm_client.py` - Unified LLM client factory
- `codes/1_planning_hf.py` - HuggingFace planning agent
- `codes/2_analyzing_hf.py` - HuggingFace analysis agent
- `codes/3_coding_hf.py` - HuggingFace coding agent
- `scripts/run_hf.sh` - Run script for JSON input
- `scripts/run_latex_hf.sh` - Run script for LaTeX input

## Documentation

See `presentations/HUGGINGFACE_INTEGRATION.md` for detailed documentation.

## Example Output

```bash
$ bash run_hf.sh

Transformer
------- Preprocess -------
[SAVED] ../examples/Transformer_cleaned.json

------- PaperCoder (HuggingFace) -------
[Planning] Overall plan
============================================
[Planning output...]
============================================

[Planning] Architecture design
[Planning] Logic design
[Planning] Configuration file generation

[ANALYSIS] dataset_loader.py
[ANALYSIS] model.py
...

[CODING] dataset_loader.py
[CODING] model.py
...

Repository generated at: ../outputs/Transformer_repo/
```

## Troubleshooting

### "Module 'huggingface_hub' not found"

```bash
pip install --upgrade huggingface_hub
```

### "HF_TOKEN not set"

```bash
export HF_TOKEN="your_token"
```

Get your token from: https://huggingface.co/settings/tokens

### "Provider not supported"

The default provider is `featherless-ai`. Check InferenceClient documentation for other supported providers.

## Benefits

1. **No local GPU needed** - Unlike vLLM
2. **Access to diverse models** - Not limited to OpenAI
3. **Cost flexibility** - Choose from various pricing tiers
4. **Easy switching** - Same interface as other backends
5. **Production-ready** - Built on proven HuggingFace infrastructure

## QuantDSL Project - Python to Rust Translation

### Overview

The QuantDSL project uses HuggingFace models to assist with translating a Python quantitative finance DSL to Rust. This specialized workflow includes:

1. **Error diagnosis** - Run Python tests and identify DSL issues
2. **Type inference** - Add LLM-inferred type annotations
3. **Translation strategy** - Evaluate PyO3, RustPython, PytoMany
4. **Import mapping** - Map Python modules to Rust crates
5. **Scenario validation** - Compare interest rate swap calculations

### Quick Start

```bash
# Set your HuggingFace token
export HF_TOKEN="your_token_here"

# Run QuantDSL workflow
cd scripts
bash run_quantdsl_hf.sh
```

### What This Does

The script will:
- Run Python tests to identify errors in QuantDSL
- Use HuggingFace models to infer types for all Python code
- Analyze module imports and suggest Rust equivalents
- Research and recommend Python-to-Rust translation approaches
- Execute interest rate swap scenarios for validation
- Generate comprehensive documentation

### Configuration

Edit `scripts/run_quantdsl_hf.sh` to customize:

```bash
# Model for code analysis and type inference
HF_MODEL="deepseek-ai/deepseek-coder-33b-instruct"

# Model for reasoning tasks (translation strategy)
HF_REASONING_MODEL="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"

# Target Python package for translation
QUANTDSL_REPO="path/to/quantdsl"
```

### Outputs

The workflow generates:
- `outputs/quantdsl_errors.txt` - Test failure analysis
- `outputs/quantdsl_typed/` - Type-annotated Python code
- `outputs/quantdsl_imports.json` - Import dependency map
- `outputs/translation_strategy.md` - Recommended translation approach
- `outputs/rust_mapping.json` - Python-to-Rust module mappings
- `outputs/swap_validation_report.md` - Scenario comparison results

### Models Recommended for This Task

**For Type Inference & Code Analysis:**
```bash
HF_MODEL="deepseek-ai/deepseek-coder-33b-instruct"
# or
HF_MODEL="codellama/CodeLlama-34b-Instruct-hf"
```

**For Strategic Reasoning:**
```bash
HF_REASONING_MODEL="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
# or
HF_REASONING_MODEL="meta-llama/Llama-3.1-70B-Instruct"
```

### Project Documentation

- Full specification: `data_context/quantDSL.md`
- Architecture diagrams: Generated in `outputs/quantdsl_diagrams/`
- Developer notes: `outputs/quantdsl_dev_notes.md`

## What's Next?

Try different models by changing `HF_MODEL` in `run_hf.sh`:

```bash
# Reasoning model (default)
HF_MODEL="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"

# DeepSeek Coder
HF_MODEL="deepseek-ai/deepseek-coder-33b-instruct"

# Any InferenceClient-compatible model
HF_MODEL="your-favorite-model"
```

## Support

- Full documentation: `presentations/HUGGINGFACE_INTEGRATION.md`
- Architecture diagrams: `presentations/*.dot`
- Original research: [Paper2Code arXiv](https://arxiv.org/abs/2504.17192)
- QuantDSL project: `data_context/quantDSL.md`
