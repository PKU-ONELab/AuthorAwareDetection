"""Detector registry and shared inference helpers.

Detector wrappers intentionally use lazy imports so that installing one optional
component is not required to list or run another detector. For example, missing
UniLM/Fast-DetectGPT dependencies should not break `chatgpt-roberta` usage.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any


DETECTOR_INFO = {
    "chatgpt-roberta": {
        "dependency": "lightweight Hugging Face detector",
        "notes": "Downloads/loads the ChatGPT-RoBERTa detector from Hugging Face.",
    },
    "gpt2-base": {
        "dependency": "local/Hugging Face weights",
        "notes": "GPT-2 detector wrapper; can use GPT2_DETECTOR_WEIGHTS_DIR.",
    },
    "gpt2-large": {
        "dependency": "local/Hugging Face weights",
        "notes": "Larger GPT-2 detector wrapper; can use GPT2_DETECTOR_WEIGHTS_DIR.",
    },
    "gltr": {
        "dependency": "transformers + torch",
        "notes": "GLTR-style statistical detector.",
    },
    "detectgpt": {
        "dependency": "heavy GPU/model setup",
        "notes": "DetectGPT perturbation-based detector; slower than classifier wrappers.",
    },
    "fastdetectgpt": {
        "dependency": "heavy GPU/model setup",
        "notes": "Fast-DetectGPT scoring wrapper with local reference statistics.",
    },
    "fastdetectllm": {
        "dependency": "heavy GPU/model setup",
        "notes": "Fast-DetectGPT wrapper using log-rank scoring.",
    },
    "llmdet": {
        "dependency": "UniLM/tokenizer components",
        "notes": "Requires upstream UniLM pieces; see detection/models/llmdet/README.md.",
    },
    "radar": {
        "dependency": "model/checkpoint setup",
        "notes": "RADAR detector wrapper.",
    },
    "binoculars": {
        "dependency": "heavy GPU/model setup",
        "notes": "Binoculars detector wrapper.",
    },
    "gptzero": {
        "dependency": "API key",
        "notes": "Requires GPTZERO_API_KEY.",
    },
    "zerogpt": {
        "dependency": "API key",
        "notes": "Requires ZEROGPT_API_KEY.",
    },
    "originality_ai": {
        "dependency": "API key",
        "notes": "Requires ORIGINALITY_API_KEY.",
    },
    "winston_ai": {
        "dependency": "API key",
        "notes": "Requires WINSTON_API_KEY.",
    },
}


class Detector:
    """Shared interface for all detectors."""

    def inference(self, texts: list[str]) -> list[float]:
        """Return scores from 0 to 1.

        0 indicates likely human-written text, and 1 indicates likely
        machine-generated text.
        """
        raise NotImplementedError


def available_detectors() -> list[str]:
    """Return supported detector registry names in documentation order."""

    return list(DETECTOR_INFO)


def _dependency_error(detector_name: str, error: Exception) -> ImportError:
    info = DETECTOR_INFO.get(detector_name, {})
    dependency = info.get("dependency", "optional dependency")
    notes = info.get("notes", "")
    message = (
        f"Could not load detector '{detector_name}'. It needs {dependency}. "
        f"{notes} Original import error: {error}"
    )
    wrapped = ImportError(message)
    wrapped.__cause__ = error
    return wrapped


def get_detector(detector_name: str) -> Detector:
    """Instantiate a detector by public registry name."""

    try:
        if detector_name == "gpt2-base":
            from models.gpt2_detector.gpt2_detector import GPT2Detector

            return GPT2Detector("gpt2-base")
        if detector_name == "gpt2-large":
            from models.gpt2_detector.gpt2_detector import GPT2Detector

            return GPT2Detector("gpt2-large")
        if detector_name == "gltr":
            from models.gltr.gltr import GLTR

            return GLTR()
        if detector_name == "chatgpt-roberta":
            from models.chatgpt_roberta_detector.chatgpt_detector import ChatGPTDetector

            return ChatGPTDetector()
        if detector_name == "gptzero":
            from models.gptzero.gptzero import GPTZero

            return GPTZero()
        if detector_name == "zerogpt":
            from models.zerogpt.zerogpt import ZeroGPT

            return ZeroGPT()
        if detector_name == "detectgpt":
            from models.detectgpt.detectgpt import DetectGPT

            return DetectGPT()
        if detector_name == "fastdetectgpt":
            from models.fast_detectgpt.fast_detectgpt import FastDetectGPT

            return FastDetectGPT()
        if detector_name == "fastdetectllm":
            from models.fast_detectgpt.fast_detectgpt import FastDetectGPT

            return FastDetectGPT(use_log_rank=True)
        if detector_name == "llmdet":
            from models.llmdet.llmdet import LLMDet

            return LLMDet()
        if detector_name == "radar":
            from models.radar.radar import Radar

            return Radar()
        if detector_name == "winston_ai":
            from models.winston_ai.winston_ai import WinstonAI

            return WinstonAI()
        if detector_name == "originality_ai":
            from models.originality_ai.originality_ai import OriginalityAI

            return OriginalityAI()
        if detector_name == "binoculars":
            from models.binoculars.binoculars import Binoculars

            return Binoculars()
    except ImportError as error:
        raise _dependency_error(detector_name, error)

    valid = ", ".join(available_detectors())
    raise ValueError(f"Invalid detector name '{detector_name}'. Available detectors: {valid}")


def run_detection(inference_fn: Callable[[list[str]], list[Any]], df):
    """Run a detector over paired human/AI text columns."""

    required_columns = {"human_text", "ai_text"}
    missing_columns = required_columns - set(df.columns)
    if missing_columns:
        raise ValueError(f"Input data is missing required columns: {sorted(missing_columns)}")

    scores_df = df.copy()
    scores_df["human_prediction"] = inference_fn(df["human_text"].tolist())
    scores_df["ai_prediction"] = inference_fn(df["ai_text"].tolist())
    return scores_df
