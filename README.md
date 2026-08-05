# Holistic Document-level Rewriting (HDR)

Official implementation of the **Holistic Document-level Rewriting (HDR)** framework for compressing scientific papers while preserving AI-based peer review quality.

---

## Overview

Holistic Document-level Rewriting (HDR) compresses an entire scientific paper by rewriting the manuscript as a whole.

Unlike section-wise compression methods, HDR allows a large language model to reorganize content globally, remove redundancy, improve coherence, and generate a shorter version of the paper while preserving its essential scientific contributions.

The framework is designed for AI-assisted scientific paper screening, where reducing document length can significantly decrease inference cost while maintaining reliable downstream review quality.

---

## Features

- Whole-document compression
- Global document optimization
- Multiple target page budgets
- Prompt-based compression pipeline
- Automatic document rendering
- Batch processing support

---

## Repository Structure

```text
compression_framework_HDR/
├── batch_runner.py            # Batch compression pipeline
├── compressor.py              # Core compression engine
├── config.py                  # Configuration
├── document_renderer.py       # Render compressed document
├── gemini_client.py           # Gemini API interface
├── markdown_cleaner.py        # Markdown post-processing
├── markdown_converter.py      # Convert source documents to Markdown
├── prompt_builder.py          # Build compression prompts
│
├── prompts/
│   ├── common_prompt.txt
│   ├── 2page.txt
│   ├── 4page.txt
│   ├── 6page.txt
│   └── 8page.txt
│
├── templates/
│   └── article_template.tex
│
├── run_compression.py         # Main entry point
├── requirements.txt
├── LICENSE
└── test/
```

---

## Installation

```bash
git clone https://github.com/USERNAME/compression_framework_HDR.git

cd compression_framework_HDR

pip install -r requirements.txt
```

---

## Quick Start

Run compression using

```bash
python run_compression.py
```

Configuration options can be modified in

```
config.py
```

---

## How It Works

The HDR pipeline consists of the following stages:

```
Scientific Paper
        │
        ▼
Markdown Conversion
        │
        ▼
Prompt Construction
        │
        ▼
LLM-based Holistic Rewriting
        │
        ▼
Markdown Cleaning
        │
        ▼
Document Rendering
        │
        ▼
Compressed Paper
```

---

## Compression Strategy

HDR performs document-level rewriting instead of compressing sections independently.

The language model is encouraged to

- remove redundant information
- merge repeated concepts
- improve global coherence
- reorganize content when appropriate
- satisfy the target page budget

This enables flexible optimization of the manuscript while preserving its core scientific content.

---

## Requirements

- Python 3.10+
- Gemini API
- Dependencies listed in `requirements.txt`

---

## Citation



## License

MIT License
