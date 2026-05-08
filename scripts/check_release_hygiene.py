#!/usr/bin/env python3
"""Lightweight public-release hygiene checks."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_PARTS = {'.git', '.venv', 'venv', '__pycache__'}
SKIP_SUFFIXES = {'.jpg', '.jpeg', '.png', '.gif', '.pdf', '.pt', '.pth', '.bin', '.safetensors', '.pkl', '.joblib', '.pyc'}
PATTERNS = {
    'stale_src_layout': re.compile(r'\./src|src/data|src/detectors'),
    'private_home_path': re.compile(r'/home/[^\s"\']+|/Users/[^\s"\']+'),
    'private_pretrain_path': re.compile(r'/data2?/pretrain'),
    'hardcoded_cuda': re.compile(r'CUDA_VISIBLE_DEVICES='),
    'api_key_file': re.compile(r'api_keys\.py'),
    'openai_like_secret': re.compile(r'sk-[A-Za-z0-9_-]{20,}'),
    'google_like_secret': re.compile(r'AIza[0-9A-Za-z_-]{20,}'),
    'unfinished_marker': re.compile(r'\bTODO\b|\bFIXME\b|^\s*pass\s*$', re.MULTILINE),
}

failures: list[str] = []
for path in ROOT.rglob('*'):
    if path == Path(__file__).resolve():
        continue
    if not path.is_file() or SKIP_PARTS & set(path.parts) or path.suffix.lower() in SKIP_SUFFIXES:
        continue
    try:
        text = path.read_text(encoding='utf-8')
    except UnicodeDecodeError:
        continue
    rel = path.relative_to(ROOT)
    for name, pattern in PATTERNS.items():
        if pattern.search(text):
            failures.append(f'{rel}: matched {name}')

if failures:
    print('Release hygiene check failed:')
    for item in failures[:100]:
        print(f'  - {item}')
    if len(failures) > 100:
        print(f'  ... {len(failures)-100} more')
    sys.exit(1)

print('release hygiene ok')
