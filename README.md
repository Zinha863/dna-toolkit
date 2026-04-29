# 🧬 DNA Toolkit

A simple Python project for analyzing DNA sequences.

---

## 📌 Description

This project is a beginner-friendly bioinformatics tool built in Python.  
It allows basic analysis of DNA sequences, including codon extraction, nucleotide counting, and motif searching.

---

## ⚙️ Features

- 🔬 Extract codons and their positions
- 🧬 Detect start codon (ATG)
- 🛑 Detect stop codons (TAA, TAG, TGA)
- 📊 Count nucleotides (A, T, C, G)
- 🔍 Search for specific codon motifs

---

## 🚀 How to Run

1. Clone the repository or download the files
2. Run the Python script:

```bash
python DNA_toolkit.py
```
---

## 🧬 DNA Sequence Example

### Input:
ATGCGATGCTAAATG

### Output:
Start codon found at: [1, 5]
Stop codon found at: [3]
A: 4, T: 4, C: 3, G: 5
