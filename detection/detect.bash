#!/usr/bin/env bash

# Exit immediately if a command exits with a non-zero status.
set -e

# Optional: Activate your virtual environment if needed.
# source /path/to/venv/bin/activate

BASE_DATA_PATH="data/predict"





# Wait until at least two GPUs are available

#while [ -z "$CUDA_VISIBLE_DEVICES" ] || [ $(echo "$CUDA_VISIBLE_DEVICES" | tr ',' '\n' | wc -l) -lt 2 ]; do
#     echo "Less than 4 GPUs available. Waiting for 5 minutes..."
#     sleep 300
#     export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader,nounits | awk -F', ' '{if ($2/$3 <= 0.02) print $1}' | paste -sd "," -)
#     echo "CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
# done

# echo "At least 2 GPUs are available. Proceeding..."


# wait until at least one GPU is available

#while [ -z $CUDA_VISIBLE_DEVICES ]; do
    #echo "No GPU available. Waiting for 5 minutes..."
    #sleep 300
    #export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader,nounits | awk -F',' '{if ($2/$3 <= 0.02) print $1}' | paste -sd "," -)
    #echo "CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
#done


# # 设定可见的GPU设备
# export CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader,nounits | awk -F',' '{if ($2/$3 <= 0.02) print $1}' | paste -sd "," -)
# echo "CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES"
export CUDA_VISIBLE_DEVICES="5"









OUTPUT_DIR="outputs/detection"                 

# Create OUTPUT_DIR if it doesn't exist
mkdir -p "${OUTPUT_DIR}"

# List of detector names. They match the "if" checks in get_detector() in detector.py.
DETECTORS=(
  "gpt2-base"
  "gpt2-large"
  "gltr"
  "chatgpt-roberta"
  "detectgpt"
  "llmdet"
  "radar"
  "binoculars"
  "fastdetectllm"
  "fastdetectgpt"
  # "winston_ai"
  # "originality_ai"
  # "gptzero"
  # "zerogpt"
)

# model_names=("Qwen2.5-72B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-32B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct" "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409")

# reverse 
model_names=("Mistral-Small-Instruct-2409" "llama3.2-3b-instruct" "llama3.2-1b-instruct" "llama3.1-8b-instruct" "Qwen2.5-14B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-32B-Instruct" "llama3.1-70b-instruct" "Qwen2.5-72B-Instruct")

# model_names=("Qwen2.5-32B-Instruct" "Qwen2.5-0.5B-Instruct" "Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct" "Qwen2.5-7B-Instruct" "Qwen2.5-14B-Instruct" "llama3.1-8b-instruct" "llama3.2-1b-instruct" "llama3.2-3b-instruct" "Mistral-Small-Instruct-2409")

# reverse 
# model_names=("Qwen2.5-1.5B-Instruct" "Qwen2.5-3B-Instruct")



echo "Starting detection runs..."

# Loop over each detector name
for DETECTOR in "${DETECTORS[@]}"; do
  for model in "${model_names[@]}"; do
    echo "Running detection with detector: ${DETECTOR}"
    echo "Running detection with model: ${model}"
    # Define the data path for the current detector
    DATA_PATH="${BASE_DATA_PATH}/${model}.csv"

    # Define the output JSON file name for each detector
    OUTPUT_PATH="${OUTPUT_DIR}/${DETECTOR}_predictions_${model}.csv"
    if [ -f "$OUTPUT_PATH" ]; then
      echo "Skipping: Output file '$OUTPUT_PATH' already exists."
      continue
    fi

    python detect_cli.py \
      --model "${DETECTOR}" \
      --data_path "${DATA_PATH}" \
      --output_path "${OUTPUT_PATH}"

    echo "Finished detector: ${DETECTOR}"
    echo "Results saved to: ${OUTPUT_PATH}"
    echo "--------------------------------------"

  done
done 

echo "All detections completed!"




# cd ./src/detector
