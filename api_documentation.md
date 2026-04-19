# PDF QA Tool - API Documentation

## Endpoints

### POST /upload
Upload a PDF file for processing.

**Request**: Multipart form data with 'file' field containing PDF.

**Response**: 
```json
{
  "message": "PDF uploaded and processed successfully"
}
```

### POST /ask
Ask a question about the uploaded PDF.

**Request**:
```json
{
  "question": "What is the main topic of the document?"
}
```

**Response**:
```json
{
  "answer": "The main topic is..."
}
```