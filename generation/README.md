# Generation

Scripts for constructing author-aware prompts and generating AI-written essays. Prompt templates live in `generation/prompts/`; role-code dictionaries live in `data/author_roles/`.

Main entry point:

```bash
python generation/gen.py \
  --model_name Qwen2.5-7B-Instruct \
  --task_name PTJ \
  --output_path data/generator/Qwen2.5-7B-Instruct_PTJ.json
```

`run.bash` runs the full model/task grid. Set `CUDA_VISIBLE_DEVICES` yourself if needed; the script no longer hard-codes a GPU ID.
