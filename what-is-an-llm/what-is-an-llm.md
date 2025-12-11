# What is an LLM & How It Works

![What is an LLM](./what-is-an-llm.png)

This document outlines the definition, components, and operational workflow of a Large Language Model (LLM).

## Part 1: What is an LLM?
**Large Language Model**

An LLM is a "Massive AI Model" characterized by the following key attributes:

* **Trained on Vast Internet Data:** It learns from trillions of words sourced from books, articles, code, and video transcripts.
* **Deep Learning:** It utilizes deep neural networks, specifically the **Transformer** architecture.
* **Billions of Parameters:** These are the "weights" or knowledge that the model learned during its training phase.
* **Understand & Generates Language:** It is capable of performing tasks such as text generation, translation, summarization, and question answering.

---

## Part 2: How Does an LLM Work? (Process Flow)

The infographic details a 5-step process flow describing how an LLM processes a user request.

### Step 1: Input (Prompt)
* **Action:** The user provides a text input.
* **Example:** Typing a question or request like "Write a poem about AI".

### Step 2: Tokenization & Embedding
* **Tokenization:** The system breaks the input text into "tokens" (which can be words or subwords).
* **Embedding:** These tokens are converted into numerical vectors called "embeddings" that capture the semantic meaning of the words.

### Step 3: Transformer Architecture (The "Engine")
This is the core processing unit utilizing Transformer Encoder/Decoder Layers.
* **Parallel Processing:** The architecture processes tokens in parallel rather than sequentially.
* **Self-Attention Mechanism:** This critical component weighs the importance of different words in the sentence to understand context and relationships (e.g., relating "the" to specific parts of the sentence).

### Step 4: Probability & Prediction
* **Action:** The model predicts the most likely next token or word in the sequence based on the established context.
* **Visual:** The image shows the model assigning probabilities (e.g., 7%, 3%, 5%) to potential next words.

### Step 5: Output Generation
* **Action:** The model produces human-like text, generating one token at a time.
* **Loop:** It iteratively repeats this process to form complete sentences or paragraphs.

### *Additional Note: Iterative Refinement*
* **RLHF:** The model can be fine-tuned using **Reinforcement Learning from Human Feedback (RLHF)** to ensure better, more accurate responses.
