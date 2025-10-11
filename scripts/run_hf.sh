# export HF_TOKEN=""

HF_MODEL="Jianyuan1/deepseek-r1-14b-cot-math-reasoning-full"
HF_PROVIDER="featherless-ai"
TEMPERATURE=0.1
TOP_P=0.8

PAPER_NAME="Transformer"
PDF_PATH="../examples/Transformer.pdf" # .pdf
PDF_JSON_PATH="../examples/Transformer.json" # .json
PDF_JSON_CLEANED_PATH="../examples/Transformer_cleaned.json" # _cleaned.json
OUTPUT_DIR="../outputs/Transformer"
OUTPUT_REPO_DIR="../outputs/Transformer_repo"

mkdir -p $OUTPUT_DIR
mkdir -p $OUTPUT_REPO_DIR

echo $PAPER_NAME

echo "------- Preprocess -------"

python ../codes/0_pdf_process.py \
    --input_json_path ${PDF_JSON_PATH} \
    --output_json_path ${PDF_JSON_CLEANED_PATH}


echo "------- PaperCoder (HuggingFace) -------"

python ../codes/1_planning_hf.py \
    --paper_name $PAPER_NAME \
    --hf_model ${HF_MODEL} \
    --hf_provider ${HF_PROVIDER} \
    --temperature ${TEMPERATURE} \
    --top_p ${TOP_P} \
    --pdf_json_path ${PDF_JSON_CLEANED_PATH} \
    --output_dir ${OUTPUT_DIR}


python ../codes/1.1_extract_config.py \
    --paper_name $PAPER_NAME \
    --output_dir ${OUTPUT_DIR}

cp -rp ${OUTPUT_DIR}/planning_config.yaml ${OUTPUT_REPO_DIR}/config.yaml

python ../codes/2_analyzing_hf.py \
    --paper_name $PAPER_NAME \
    --hf_model ${HF_MODEL} \
    --hf_provider ${HF_PROVIDER} \
    --temperature ${TEMPERATURE} \
    --top_p ${TOP_P} \
    --pdf_json_path ${PDF_JSON_CLEANED_PATH} \
    --output_dir ${OUTPUT_DIR}

python ../codes/3_coding_hf.py  \
    --paper_name $PAPER_NAME \
    --hf_model ${HF_MODEL} \
    --hf_provider ${HF_PROVIDER} \
    --temperature ${TEMPERATURE} \
    --top_p ${TOP_P} \
    --pdf_json_path ${PDF_JSON_CLEANED_PATH} \
    --output_dir ${OUTPUT_DIR} \
    --output_repo_dir ${OUTPUT_REPO_DIR}
