# HuggingFace Integration Guide

## Overview

Paper2Code now supports **three LLM backends**:
1. **OpenAI API** (o3-mini, GPT-4, etc.)
2. **vLLM** (local inference with DeepSeek, Qwen, etc.)
3. **HuggingFace Inference API** (via InferenceClient) ⭐ NEW

## Architecture

### Unified Client Abstraction

All LLM backends are now unified through the `llm_client.py` module:

```python
# codes/llm_client.py
├── BaseLLMClient (ABC)
├── OpenAIClient
├── VLLMClient
├── HuggingFaceClient  # NEW
└── create_llm_client() # Factory function
```

### Client Creation

```python
from llm_client import create_llm_client

# OpenAI
client = create_llm_client(
    provider="openai",
    api_key=os.environ["OPENAI_API_KEY"],
    model="o3-mini"
)

# vLLM (local)
client = create_llm_client(
    provider="vllm",
    model="deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct",
    tp_size=2,
    max_model_len=128000
)

# HuggingFace (NEW)
client = create_llm_client(
    provider="huggingface",
    api_key=os.environ["HF_TOKEN"],
    model="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full",
    hf_provider="featherless-ai",
    temperature=0.1,
    top_p=0.8
)
```

## New Files

### Implementation Files

1. **`codes/llm_client.py`** - Unified client factory
   - Abstract base class for all LLM clients
   - Three concrete implementations (OpenAI, vLLM, HuggingFace)
   - Factory pattern for easy instantiation

2. **`codes/1_planning_hf.py`** - HuggingFace planning agent
3. **`codes/2_analyzing_hf.py`** - HuggingFace analysis agent
4. **`codes/3_coding_hf.py`** - HuggingFace coding agent

### Run Scripts

1. **`scripts/run_hf.sh`** - Run with HuggingFace (JSON input)
2. **`scripts/run_latex_hf.sh`** - Run with HuggingFace (LaTeX input)

## Usage

### Quick Start with HuggingFace

```bash
# Set your HuggingFace token
export HF_TOKEN="your_hf_token_here"

# Run Paper2Code with HuggingFace backend
cd scripts
bash run_hf.sh
```

### Configuration Options

Edit `run_hf.sh` to customize:

```bash
HF_MODEL="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
HF_PROVIDER="featherless-ai"  # or other InferenceClient providers
TEMPERATURE=0.1
TOP_P=0.8
```

### Supported HuggingFace Providers

The `huggingface_hub.InferenceClient` supports multiple providers:
- **featherless-ai** (default)
- Any provider compatible with InferenceClient API

### Supported Models

Any model compatible with HuggingFace InferenceClient's chat completion API:
- `Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full`
- `deepseek-ai/deepseek-coder-33b-instruct`
- Any other chat-compatible model

## Comparison of Backends

| Feature | OpenAI | vLLM | HuggingFace |
|---------|--------|------|-------------|
| **Cost Tracking** | ✅ Yes | ❌ No (local) | ⚠️ Depends on provider |
| **Setup Complexity** | Easy | Complex (GPU required) | Easy |
| **Model Selection** | Limited to OpenAI | Any open-source | Provider-dependent |
| **Reasoning Models** | o3-mini with high effort | Standard | Varies by model |
| **Speed** | Fast (API) | Fastest (local) | Fast (API) |
| **Cost** | Per token | Hardware cost | Varies by provider |

## Environment Variables

```bash
# OpenAI
export OPENAI_API_KEY="your_openai_key"

# HuggingFace
export HF_TOKEN="your_hf_token"

# vLLM uses local models (no API key needed)
```

## Implementation Details

### HuggingFaceClient Features

- **Streaming support**: Can enable/disable response streaming
- **Provider flexibility**: Works with multiple inference providers
- **Temperature & Top-P control**: Fine-grained generation control
- **Compatible API**: Same interface as OpenAI and vLLM clients

### Example API Call

```python
# Create client
client = create_llm_client(
    provider="huggingface",
    api_key=os.environ["HF_TOKEN"],
    model="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
)

# Make completion
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Explain transformers."}
]

completion = client.create_completion(messages)
text = client.get_completion_text(completion)
```

## File Structure

```
Paper2Code/
├── codes/
│   ├── llm_client.py           # NEW: Unified client factory
│   ├── 1_planning.py           # OpenAI planning
│   ├── 1_planning_llm.py       # vLLM planning
│   ├── 1_planning_hf.py        # NEW: HuggingFace planning
│   ├── 2_analyzing.py          # OpenAI analysis
│   ├── 2_analyzing_llm.py      # vLLM analysis
│   ├── 2_analyzing_hf.py       # NEW: HuggingFace analysis
│   ├── 3_coding.py             # OpenAI coding
│   ├── 3_coding_llm.py         # vLLM coding
│   └── 3_coding_hf.py          # NEW: HuggingFace coding
├── scripts/
│   ├── run.sh                  # OpenAI (JSON)
│   ├── run_latex.sh            # OpenAI (LaTeX)
│   ├── run_llm.sh              # vLLM (JSON)
│   ├── run_latex_llm.sh        # vLLM (LaTeX)
│   ├── run_hf.sh               # NEW: HuggingFace (JSON)
│   └── run_latex_hf.sh         # NEW: HuggingFace (LaTeX)
└── requirements.txt            # Updated with huggingface_hub
```

## Migration from OpenAI/vLLM

### From OpenAI

Replace:
```bash
bash run.sh
```

With:
```bash
export HF_TOKEN="your_token"
bash run_hf.sh
```

### From vLLM

Replace:
```bash
bash run_llm.sh
```

With:
```bash
export HF_TOKEN="your_token"
bash run_hf.sh
```

No code changes needed - just environment variables and script selection!

## Troubleshooting

### "HF_TOKEN not set"

```bash
export HF_TOKEN="your_huggingface_token"
```

### "Provider not supported"

Check that your provider is compatible with `huggingface_hub.InferenceClient`. Default is `featherless-ai`.

### "Model not found"

Verify the model identifier is correct and accessible via the inference provider.

## Benefits of HuggingFace Integration

1. **Access to diverse models**: Use any InferenceClient-compatible model
2. **Cost flexibility**: Choose from various pricing tiers/providers
3. **No local GPU needed**: Unlike vLLM, runs via API
4. **Unified interface**: Same code patterns as OpenAI/vLLM implementations
5. **Easy switching**: Change providers without code modifications

## Future Enhancements

Potential improvements:
- [ ] Cost tracking for HuggingFace API
- [ ] Support for more inference providers
- [ ] Streaming response optimization
- [ ] Model-specific parameter tuning
- [ ] Batch processing support

## References

- [HuggingFace InferenceClient Docs](https://huggingface.co/docs/huggingface_hub/package_reference/inference_client)
- [Featherless AI](https://featherless.ai/)
- Original playground: `new_feature/huggingface_playground.context`
