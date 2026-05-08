# Fast-DetectGPT wrapper

Wrapper for Fast-DetectGPT / Fast-DetectLLM style detection. The nested `fastdetectgpt/` package contains the local inference code required by `detection/detector.py`.

The `fastdetectgpt/local_infer_ref/` JSON files are retained because the local inference wrapper uses them as reference statistics/threshold files. They are not generated benchmark outputs.
