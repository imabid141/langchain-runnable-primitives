<div align="center">

# 🦜🔗 LangChain Runnable Primitives

![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-green)
![LLMs](https://img.shields.io/badge/LLMs-HuggingFace-orange)
![Status](https://img.shields.io/badge/Status-Learning%20in%20Progress-yellow)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

### Developed by **[Ghulam Muhammad]**
*Building the foundation for Agentic AI in 2026*

---
</div>

This repository documents my hands-on learning journey with **LangChain Runnable primitives** using the **LangChain Expression Language (LCEL)**.

The goal of this project is to deeply understand how different runnable components work, how data flows through chains, and how to compose modular, debuggable LLM pipelines using real examples.

---

## 🚀 What This Repository Covers

This repo focuses on the **core Runnable primitives** provided by LangChain:

- `RunnableSequence`
- `RunnableParallel`
- `RunnableBranch`
- `RunnableLambda`
- `RunnablePassthrough`

Each file demonstrates one or more primitives in isolation or in combination, using practical and readable examples.

---

## 📂 Project Structure

```text
langchain-runnable-primitives/
├── runable_sequence.py
├── runable_parallel.py
├── runable_branch.py
├── runable_lambda.py
├── runable_passthrough.py
````

> Each file is intentionally kept simple and self-contained for clarity.

---

## 🧠 File Breakdown

### `runable_sequence.py`

Demonstrates how to compose multiple steps using LCEL (`|`) without explicitly importing `RunnableSequence`.

**Concepts:**

* Prompt → Model → Parser chaining
* Sequential data flow

---

### `runable_parallel.py`

Shows how to generate multiple outputs in parallel from the same input.

**Concepts:**

* `RunnableParallel`
* Independent prompt chains executing simultaneously

---

### `runable_branch.py`

Implements conditional logic inside a chain.

**Concepts:**

* `RunnableBranch`
* Conditional execution based on output length
* Fallback using `RunnablePassthrough`

---

### `runable_lambda.py`

Demonstrates how to inject custom Python logic into a chain.

**Concepts:**

* `RunnableLambda`
* Mixing LLM output with deterministic functions (e.g., word count)

---

### `runable_passthrough.py`

Shows how to forward data unchanged while enriching it with additional processing.

**Concepts:**

* `RunnablePassthrough`
* Combining original output with derived data

---

## 🛠 Tech Stack

* Python
* LangChain (LCEL)
* Hugging Face Inference Endpoints
* DeepSeek / compatible LLMs
* `python-dotenv` for environment management

---

## 🔐 Environment Setup

Create a `.env` file and add your Hugging Face token:

```env
HUGGINGFACEHUB_API_TOKEN=your_token_here
```

Install dependencies:

```bash
pip install langchain langchain-core langchain-huggingface python-dotenv
```

---

## 🎯 Why This Repo Exists

This is **not a production library**.

It exists to:

* Build intuition around LangChain’s runnable architecture
* Understand agentic and composable LLM workflows
* Serve as a reference for future agent and tool-based systems

---

## 📜 License

This project is for educational purposes.
