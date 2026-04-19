# PDF QA Tool - Architectural Documentation

## Overview

The PDF QA Tool is a web application that allows users to upload PDF documents and ask questions about their content using natural language processing and AI.

## Architecture

### Backend (Python/FastAPI)
- **API Layer**: Handles HTTP requests and responses
- **Services Layer**: Core business logic for PDF processing, embeddings, vector storage, and LLM interactions
- **Models Layer**: Pydantic models for request/response validation
- **Utils Layer**: Helper functions for text chunking and processing

### Frontend (React)
- **Components**: Reusable UI components for upload, chat, and answer display
- **Services**: API client for backend communication
- **Styles**: CSS for UI styling

### Data Flow
1. User uploads PDF
2. Backend extracts text and chunks it
3. Generates embeddings for chunks
4. Stores embeddings in vector database
5. User asks question
6. Backend generates embedding for question
7. Searches vector store for relevant chunks
8. Uses LLM to generate answer based on context