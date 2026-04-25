## Study Assistant
An intelligent study assistant built on top of an Qwen open-source AI using Ollama open-source tools. This tool helps you learn more effectively by analyzing your study materials and generating questions to test your understanding.

---

## Features

*  **Multi-format support**
  Supports a wide range of file formats:

  * `.pptx`, `.ppt`
  * `.docx`, `.doc`
  * `.pdf`
  * `.txt`

* **LLM-powered understanding**
  Uses a locally running Qwen model via Ollama to:

  * Extract key concepts
  * Summarize content
  * Understand context

*  **Automatic question generation**
  Generates study questions based on the material to:

  * Reinforce learning
  * Simulate exam-style testing
  * Improve retention

*  **Runs locally**
  No need to upload sensitive documents—everything runs on your machine.

---

##  Architecture Overview

1. **File Loader**
   Reads and parses input files of various formats.

2. **Text Extraction Layer**
   Extracts raw text from documents using appropriate parsers.

3. **Processing Pipeline**

   * Cleans and structures text
   * Splits into manageable chunks if needed

4. **LLM Integration (Qwen via Ollama)**

   * Feeds processed content into the model
   * Generates summaries and questions

5. **User Interaction Layer**

   * Displays extracted insights
   * Asks generated questions interactively

---

## Installation

### Prerequisites

* Python 3.8+
* Ollama installed and running
* Qwen model pulled in Ollama

```bash
ollama pull qwen
```

### Setup

```bash
git clone https://github.com/alesa-milivojevic/study-assistant.github.com
```

---

## Usage

1. Start Ollama:

```bash
ollama serve
```

2. Run the program:

```bash
python main.py <path_to_your_file>
```

Example:

```bash
python main.py notes.pdf
```

---

##  Example Output

**Input:** Lecture slides on Operating Systems
**Output:**

* Summary of key concepts (threads, scheduling, memory management)
* Questions like:

  * "What is the difference between a process and a thread?"
  * "How does virtual memory work?"

---

##  License

This project uses open-source components. Make sure to follow the licenses of:

* Qwen model
* Ollama

---

##  Disclaimer

This tool is intended to assist studying, not replace actual learning. Always verify important information from original sources.

---

##  Motivation

Studying from large amounts of material can be overwhelming. This project aims to make revision more interactive and efficient by turning passive reading into active recall.

---
