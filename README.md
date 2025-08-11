# RP_RAG - Research Paper RAG System (Prototype)

A Retrieval-Augmented Generation (RAG) system designed to process and query research papers, with support for text, tables, and images.

## Features

- **Multi-modal Processing**: Handles text, tables, and images from PDF research papers
- **Vector Database**: Uses Chroma vector store for efficient retrieval
- **Multi-Vector Retriever**: Combines different types of content for comprehensive search
- **Rate-Limited API Calls**: Built-in rate limiting for API providers (Groq, OpenAI)
- **Resumable Processing**: Saves progress to avoid losing work on interruptions

## Project Structure

```
RP_RAG/
├── raw_data/              # Original PDF files
├── parsed_data/           # Processed data
│   ├── text/             # Extracted text chunks
│   ├── tables/           # Extracted tables
│   ├── images_with_caption/ # Extracted images
│   └── summaries/        # Generated summaries
├── database/             # Vector database files
├── pdf_parser.py         # PDF parsing and extraction
├── summarizer.py         # Content summarization
├── vector_db.py          # Vector database setup and querying
└── requirements.txt      # Python dependencies
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd RP_RAG
```

2. Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   Create a `.env` file with your API keys:

```
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
```

## Usage

### 1. Parse PDF

```bash
python pdf_parser.py
```

This extracts text, tables, and images from the PDF in `raw_data/`.

### 2. Generate Summaries

```bash
python summarizer.py
```

This generates summaries for all extracted content using AI models.

### 3. Build Vector Database

```bash
python vector_db.py
```

This creates the vector database and allows you to query the research paper.

## Configuration

### API Providers

The system supports multiple AI providers:

- **Groq**: Fast, cost-effective for text processing
- **OpenAI**: High-quality for complex tasks

### Rate Limiting

Built-in rate limiting prevents API quota issues:

- Automatic retry with exponential backoff
- Configurable delays between requests
- Progress saving to resume interrupted processing

## Dependencies

- `unstructured`: PDF parsing and element extraction
- `langchain`: RAG framework and LLM integration
- `langchain-groq`: Groq API integration
- `langchain-openai`: OpenAI API integration
- `chromadb`: Vector database
- `torch`: PyTorch for GPU acceleration
- `PIL`: Image processing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Troubleshooting

### Rate Limit Issues

If you encounter rate limit errors:

1. Check your API quota
2. Increase delays in the processing functions
3. Use a different API provider

### Memory Issues

For large PDFs:

1. Reduce chunk sizes in `pdf_parser.py`
2. Process in smaller batches
3. Use GPU acceleration if available

### API Key Issues

Ensure your `.env` file contains valid API keys and is in the project root directory.
