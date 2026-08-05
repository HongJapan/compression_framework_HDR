# Holistic Document-level Rewriting (HDR)

Official implementation of the **Holistic Document-level Rewriting (HDR)** framework for compressing scientific papers while preserving AI-based peer review quality.

---

## Overview

HDR compresses an entire scientific paper through holistic rewriting rather than compressing individual sections independently.

Instead of preserving the original document structure, HDR allows a large language model to reorganize information globally, remove redundancy, and rewrite the manuscript into a shorter version while maintaining the essential scientific content.

This repository accompanies our study on review-preserving scientific paper compression.

---

## Framework

Original Paper
        │
        ▼
Whole-document Prompt
        │
        ▼
Large Language Model
        │
        ▼
Holistically Rewritten Paper
        │
        ▼
Compressed Manuscript

---

## Key Features

- Whole-document compression
- Global content optimization
- Flexible document restructuring
- Multiple target compression budgets
- Simple pipeline for reproducing experiments

---

## Repository Structure

```
.
├── prompts/
│   ├── system_prompt.txt
│   └── compression_prompt.txt
│
├── src/
│   ├── compressor.py
│   ├── parser.py
│   ├── utils.py
│   └── ...
│
├── examples/
│   ├── input/
│   └── output/
│
├── requirements.txt
└── README.md
```

---

## Installation

```bash
git clone https://github.com/yourname/compression_framework_HDR.git

cd compression_framework_HDR

pip install -r requirements.txt
```

---

## Usage

Compress a paper:

```bash
python compress.py \
    --input sample.pdf \
    --output compressed.pdf \
    --pages 3
```

or

```python
from hdr import HDRCompressor

compressor = HDRCompressor()

compressor.compress(
    input_file="paper.pdf",
    output_file="compressed.pdf",
    target_pages=3
)
```

---

## Compression Strategy

HDR performs document-level rewriting.

Rather than preserving section boundaries, the model is encouraged to:

- remove redundancy
- merge repeated ideas
- reorganize information
- improve overall coherence
- satisfy the target length budget

---

## Citation



## License

MIT License
