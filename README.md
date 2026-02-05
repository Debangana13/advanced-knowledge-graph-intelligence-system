# Advanced Knowledge Graph Intelligence System

## Overview
This is an intelligent Knowledge Graph system that combines Neo4j graph database with advanced vector search capabilities for enhanced information retrieval and question answering.

## Features
- **Hybrid Retrieval**: Combines vector similarity search with graph-based traversal
- **Multi-format Data Ingestion**: Supports PDF, CSV, and database sources
- **Entity Relationship Extraction**: Advanced NLP for knowledge extraction
- **Intelligent Question Answering**: Context-aware responses using RAG architecture
- **Scalable Architecture**: Modular design for easy extension and maintenance

## Technology Stack
- **Graph Database**: Neo4j
- **Vector Store**: FAISS
- **LLM**: Groq API
- **NLP**: spaCy
- **Embeddings**: Sentence Transformers
- **UI**: Chainlit for interactive interface

## Installation

1. Clone the repository
   ```bash
   git clone https://github.com/yourusername/advanced-knowledge-graph-intelligence-system.git
   cd advanced-knowledge-graph-intelligence-system
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On Linux/Mac
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` with your actual credentials:
   ```
   NEO_4J_URI=your_neo4j_uri
   PASSWORD=your_neo4j_password
   GROQ_API_KEY=your_groq_api_key
   ```

5. Download spaCy model:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## Usage

### Data Ingestion
```bash
python main.py
```

### Interactive Interface
```bash
chainlit run app.py
```

## Architecture
The system follows a modular pipeline architecture:
1. **Data Ingestion**: Multi-source data processing
2. **Entity Extraction**: NLP-based relationship identification
3. **Vector Embedding**: Semantic representation creation
4. **Hybrid Retrieval**: Combined vector and graph search
5. **Response Generation**: Context-aware answer generation

## Project Structure
```
src/
├── knowledge_graph/
│   ├── components/          # Core processing modules
│   ├── config/             # Configuration management
│   ├── pipeline/           # Processing pipelines
│   ├── utils/              # Utility functions
│   └── logger/             # Logging system
```

## License
MIT License
