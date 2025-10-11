#!/bin/bash

# QuantDSL Python to Rust Translation - HuggingFace Workflow
# This script uses HuggingFace models to assist with translating QuantDSL

# export HF_TOKEN=""

# Model configuration
HF_MODEL="Qwen/Qwen3-Coder-30B-A3B-Instruct"
HF_PROVIDER="nebius"
TEMPERATURE=0.1
TOP_P=0.8

# Project configuration
PAPER_NAME="QuantDSL"
CONTEXT_PATH="../data_context/quantDSL.md"
OUTPUT_DIR="../outputs/QuantDSL"
OUTPUT_REPO_DIR="../outputs/QuantDSL_repo"

# Create output directories
mkdir -p $OUTPUT_DIR
mkdir -p $OUTPUT_REPO_DIR

echo "=========================================="
echo "QuantDSL Python to Rust Translation"
echo "Using HuggingFace Model: ${HF_MODEL}"
echo "=========================================="

# Convert markdown context to JSON format for processing
echo ""
echo "------- Step 1: Prepare Context -------"
python ../codes/0_quantdsl_prepare.py \
    --context_path ${CONTEXT_PATH} \
    --output_dir ${OUTPUT_DIR}

# Phase 1: Planning - Understand the translation strategy
echo ""
echo "------- Step 2: Planning (Translation Strategy) -------"
python ../codes/1_planning_hf.py \
    --paper_name $PAPER_NAME \
    --hf_model ${HF_MODEL} \
    --hf_provider ${HF_PROVIDER} \
    --temperature ${TEMPERATURE} \
    --top_p ${TOP_P} \
    --paper_format "JSON" \
    --pdf_json_path ${OUTPUT_DIR}/quantdsl_context.json \
    --output_dir ${OUTPUT_DIR}

# Extract configuration
python ../codes/1.1_extract_config.py \
    --paper_name $PAPER_NAME \
    --output_dir ${OUTPUT_DIR}

cp -rp ${OUTPUT_DIR}/planning_config.yaml ${OUTPUT_REPO_DIR}/config.yaml

# Phase 2: Analysis - Analyze Python codebase and infer types
echo ""
echo "------- Step 3: Analysis (Type Inference & Import Mapping) -------"
python ../codes/2_analyzing_hf.py \
    --paper_name $PAPER_NAME \
    --hf_model ${HF_MODEL} \
    --hf_provider ${HF_PROVIDER} \
    --temperature ${TEMPERATURE} \
    --top_p ${TOP_P} \
    --paper_format "JSON" \
    --pdf_json_path ${OUTPUT_DIR}/quantdsl_context.json \
    --output_dir ${OUTPUT_DIR}

# Phase 3: Code Generation - Generate Rust translation
echo ""
echo "------- Step 4: Code Generation (Rust Translation) -------"
python ../codes/3_coding_hf.py \
    --paper_name $PAPER_NAME \
    --hf_model ${HF_MODEL} \
    --hf_provider ${HF_PROVIDER} \
    --temperature ${TEMPERATURE} \
    --top_p ${TOP_P} \
    --paper_format "JSON" \
    --pdf_json_path ${OUTPUT_DIR}/quantdsl_context.json \
    --output_dir ${OUTPUT_DIR} \
    --output_repo_dir ${OUTPUT_REPO_DIR}

echo ""
echo "=========================================="
echo "✅ QuantDSL Translation Complete!"
echo "Output directory: ${OUTPUT_REPO_DIR}"
echo "=========================================="
echo ""
echo "Generated artifacts:"
echo "  - Translation strategy: ${OUTPUT_DIR}/planning_artifacts/"
echo "  - Type annotations: ${OUTPUT_DIR}/analyzing_artifacts/"
echo "  - Rust code: ${OUTPUT_REPO_DIR}/"
echo ""
