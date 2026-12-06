# Scientific Conflict Detection Using Prompting Strategies

## 1. Project Overview

This project investigates how Large Language Models (LLMs) can identify scientific conflicts between pairs of research papers using different prompting strategies.

Three pairs of scientific papers from Machine Learning, Political Science and Computer Vision were selected. Two prompting strategies were evaluated:

- **Zero-shot prompting:** Direct instructions to identify the scientific disagreement.
- **Structured comparison prompting:** Step-by-step analysis of research questions, claims, methodologies, datasets and conclusions.

The experiments use a locally running Qwen2.5:3B model through Ollama.

## 2. Research Objectives

The main objectives are:

1. Identify meaningful disagreements between scientific papers.
2. Classify disagreements using six predefined conflict types.
3. Compare zero-shot and structured comparison prompting.
4. Evaluate model predictions against manually prepared gold labels.
5. Investigate whether abstracts alone provide sufficient evidence to identify scientific conflicts.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Experiment implementation |
| Ollama | Running the LLM locally |
| Qwen2.5:3B | Scientific conflict detection |
| PyMuPDF | Extracting PDF text |
| ftfy | Cleaning extracted text |
| JSON | Gold labels and model outputs |
| CSV | Evaluation results |
| VS Code | Development environment |

## 4. Project Structure

```text
scientific-conflict-detection/
│
├── papers/
│   ├── pair1/
│   ├── pair2/
│   └── pair3/
│
├── extracted_text/
│   ├── pair1/
│   ├── pair2/
│   └── pair3/
│
├── cleaned_text/
│   ├── pair1/
│   ├── pair2/
│   └── pair3/
│
├── experiment_inputs/
│   ├── pair1/
│   ├── pair2/
│   └── pair3/
│
├── gold_labels/
│   ├── pair1.json
│   ├── pair2.json
│   └── pair3.json
│
├── prompts/
│   ├── zero_shot.txt
│   └── structured_comparison.txt
│
├── outputs/
│   ├── zero_shot/
│   ├── structured_comparison/
│   └── raw/
│
├── extract_papers.py
├── clean_texts.py
├── prepare_experiment_inputs.py
├── test_ollama.py
├── test_json_mode.py
├── run_experiments.py
├── evaluate.py
├── evaluation_results.csv
└── README.md
```

## 5. Installation and Setup

### Step 1: Install Python dependencies

Install Python 3.13 and the required packages:

```bash
pip install ollama pymupdf ftfy
```

### Step 2: Install and start Ollama

Install Ollama from:

https://ollama.com/download

Download the generation model:

```bash
ollama pull qwen2.5:3b
```

Verify the model installation:

```bash
ollama list
```

Make sure the Ollama service is running before executing the Python scripts.

### Step 3: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd scientific-conflict-detection
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual GitHub repository URL.

## 6. Reproducing the Experiments

Run the following scripts in order from the project directory.

**Step 1 – Extract text from research papers**

```bash
python extract_papers.py
```

This extracts text from the six PDF documents and stores it in the `extracted_text` directory.

**Step 2 – Clean extracted text**

```bash
python clean_texts.py
```

This processes extracted text using ftfy and saves cleaned versions in `cleaned_text`.

**Step 3 – Prepare experiment inputs**

```bash
python prepare_experiment_inputs.py
```

This selects relevant paper sections and prepares the six text files used in the experiments.

**Step 4 – Test Ollama**

```bash
python test_ollama.py
python test_json_mode.py
```

These scripts check model connectivity and JSON response generation.

**Step 5 – Run the experiments**

```bash
python run_experiments.py
```

The script executes both prompting strategies on all three paper pairs, producing six model predictions.

The model is configured with:

- Model: `qwen2.5:3b`
- Temperature: `0`
- Context window setting: `32768`
- Output format: JSON

**Step 6 – Evaluate the predictions**

```bash
python evaluate.py
```

This compares predicted conflict types with the corresponding gold labels and generates `evaluation_results.csv` as a manual evaluation template.

The claim correctness, explanation quality and evaluation notes are completed through manual review.

## 7. Conflict Types

The experiment uses six predefined conflict categories:

1. `contradictory_results`
2. `methodological_disagreement`
3. `replication_failure`
4. `definition_scope_mismatch`
5. `effect_size_disagreement`
6. `outdated_information`

## 8. Experimental Results

All six model experiments completed successfully.

| Evaluation measure | Zero-shot | Structured comparison |
|---|---:|---:|
| Conflict-type accuracy | 33.3% | 0% |
| Claim accuracy | 33.3% | 66.7% |
| Average explanation quality | 1.33/5 | 2.00/5 |

Structured comparison achieved better broad claim identification and explanation scores in this experiment. However, neither strategy reliably classified the scientific conflict types.

A notable model failure occurred in Pair 2, where the zero-shot strategy incorrectly interpreted the AUC values discussed in the comment paper.

## 9. Reproducibility Notes

- Both prompting strategies receive identical prepared paper texts for each pair.
- The model runs locally through Ollama.
- Model responses are saved as JSON files.
- Raw responses are also retained for inspection.
- Gold labels are used as the reference for evaluation.
- Manual judgments are recorded in `evaluation_results.csv`.

The experiment uses selected relevant sections of the papers rather than necessarily supplying every page to the model.

## 10. Future Work

The selected paper pairs and experimental results provide a baseline for future work involving:

- Retrieval-Augmented Generation (RAG).
- Evidence retrieval from scientific papers.
- Agent-based scientific conflict detection.
- Improved evidence verification and conflict classification.

## 11. References

The six selected scientific papers are documented in the three JSON files under `gold_labels/`. Their DOI or open-access URLs are included in those files.