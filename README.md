# DocuQuery-LLM
AI-powered document Q&amp;A system using Retrieval-Augmented Generation (RAG). Users upload PDFs and ask questions in natural language. The system uses embeddings, semantic search, and an LLM to retrieve relevant document context and generate accurate answers through an interactive Streamlit interface.

📄 DocuQuery-LLM

A Retrieval-Augmented LLM system for intelligent document understanding

Overview

DocuQuery-LLM is an AI-powered document assistant that allows users to upload documents and interact with them through natural language questions. Instead of manually searching through long documents, the system uses Large Language Models (LLMs) combined with retrieval-based techniques to provide accurate and context-aware answers.

The project implements a Retrieval-Augmented Generation (RAG) pipeline where relevant information is extracted from uploaded documents and passed to a language model to generate precise responses.

This approach allows the model to answer questions grounded in the actual document content, reducing hallucinations and improving reliability.

Key Features

📂 Document Upload
Users can upload PDF documents for processing.

🧠 Context-Aware Question Answering
The system answers user questions using the knowledge contained in the uploaded document.

🔍 Semantic Search with Embeddings
Documents are converted into vector embeddings that allow the system to retrieve the most relevant text segments for each query.

⚡ Retrieval-Augmented Generation (RAG)
Instead of relying solely on the language model, the system retrieves relevant document chunks and provides them as context to the LLM.

💬 Interactive Chat Interface
A simple and user-friendly interface built with Streamlit enables real-time interaction with the document.
