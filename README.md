# Intelligent CLI Search Assistant (Mini AI System)

## Overview

This project is a **Command-Line Interface (CLI) based search assistant** that simulates a basic AI system without using any external AI/ML libraries.

It allows users to:

* Interact through natural language
* Detect user intent (greeting, help, search, exit)
* Search through local text documents
* Rank results based on relevance

The system is built from scratch using **core Python concepts**, focusing on understanding how search engines and simple AI systems work internally.

---

## Features

* Rule-based intent detection
* Text preprocessing (tokenization & cleaning)
* Document loading from local directory
* Keyword-based search engine
* Ranking using term frequency (TF)
* CLI-based interactive interface

---

## Project Structure

```
cli_search_assistant/
│
├── main.py           # Entry point (CLI interaction)
├── intent.py         # Intent detection logic
├── preprocess.py     # Text cleaning and tokenization
├── search.py         # Document loading and search engine
├── documents/        # Sample text documents
│   ├── doc1.txt
│   ├── doc2.txt
│   ├── doc3.txt
└── README.md
```

---

## How It Works

### 1. User Input

The user enters a query in the CLI.

### 2. Intent Detection

The system identifies the user's intent using keyword-based rules:

* Greeting → responds politely
* Help → shows guidance
* Search → triggers document search
* Exit → terminates program

### 3. Preprocessing

Text is cleaned and tokenized:

* Lowercasing
* Removing punctuation
* Splitting into words

### 4. Search Engine

* Query and documents are converted into tokens
* Each document is scored based on word frequency
* Results are ranked by relevance

---

## Example Usage

```
Enter the option: find AI projects

Search Results:
doc2.txt (score: 4)
doc1.txt (score: 2)
```

---

## Core Concepts Used

* String manipulation
* File handling in Python
* Dictionaries and lists
* Looping and conditionals
* Basic information retrieval (Term Frequency)

---

## Constraints

* No external AI/ML libraries used
* No NLP libraries (like NLTK, spaCy)

Everything is implemented manually to understand the fundamentals.

---

## Possible Improvements

* TF-IDF ranking instead of simple frequency
* Stopword removal (e.g., "the", "is", "and")
* Better intent classification
* Snippet extraction from documents
* Fuzzy matching / partial matches
* GUI or web interface

---

## Learning Outcomes

Through this project, I learned:

* How search engines process and rank text
* How to design modular Python systems
* How to handle files and text data efficiently
* How basic “AI-like” systems work without ML
