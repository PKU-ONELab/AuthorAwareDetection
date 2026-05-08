# Third-party notices

This repository contains AuthorAwareDetection release code plus small detector wrappers that interface with or adapt public detector projects. The project-level code is Apache-2.0 under `LICENSE`; third-party components keep their original notices and license terms where applicable.

This file is meant to make reuse safer and clearer for downstream users. If you use one of the detector wrappers in a paper or product, also cite/check the corresponding upstream project.

## Detector wrappers and upstream sources

| Path | Upstream/source | License / notice | Notes |
|---|---|---|---|
| `detection/models/fast_detectgpt/fastdetectgpt/` | Fast-DetectGPT by Guangsheng Bao et al., https://github.com/baoguangsheng/fast-detect-gpt | MIT License. A copy is provided at `detection/models/fast_detectgpt/fastdetectgpt/LICENSE`. | Vendored lightweight source/reference files needed by the wrapper. Large checkpoints are not included. |
| `detection/models/gltr/gltr_model.py` | GLTR / detecting-fake-text, https://github.com/HendrikStrobelt/detecting-fake-text | Apache-2.0 upstream. | Adapted GLTR-style scoring code. |
| `detection/models/detectgpt/` | DetectGPT-style detector implementation | Check upstream paper/project before redistribution beyond this release. | Requires local model setup; no large weights are included. |
| `detection/models/binoculars/` | Binoculars detector wrapper | Check upstream paper/project license and cite the original work. | Heavy model dependencies are not vendored. |
| `detection/models/radar/` | RADAR detector wrapper | Check upstream paper/project license and cite the original work. | Model/checkpoint setup is external. |
| `detection/models/llmdet/` | LLMDet / UniLM components | Requires upstream UniLM/tokenizer components. | See `detection/models/llmdet/README.md`; no UniLM source tree or checkpoint is vendored. |
| `detection/models/gpt2_detector/` | GPT-2 detector wrapper | Uses external model weights. | Weights can be downloaded or supplied locally via `GPT2_DETECTOR_WEIGHTS_DIR`. |
| API detectors: `gptzero`, `zerogpt`, `originality_ai`, `winston_ai` | Commercial detector APIs | Subject to each service's terms. | API keys are read from environment variables and are not included. |

## Fast-DetectGPT reference statistics

`detection/models/fast_detectgpt/fastdetectgpt/local_infer_ref/*.json` contains small reference statistics used by the Fast-DetectGPT local inference code. They are retained because the wrapper may need them for scoring/calibration; they are not benchmark outputs from AuthorAwareDetection.

## Redistribution note

Before publishing a fork, verify the license of any newly added detector implementation, model checkpoint, or copied upstream file. Keep heavyweight checkpoints and generated predictions outside git unless the upstream license and file size are explicitly appropriate for redistribution.
