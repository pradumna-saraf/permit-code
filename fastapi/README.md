# FastAPI Permit Demo

A FastAPI application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Python 3.13+
- uv (recommended) or pip

## Setup

1. **Navigate to the FastAPI directory:**
   ```bash
   cd fastapi
   ```

2. **Install dependencies using uv:**
   ```bash
   uv sync
   ```

   Or using pip:
   ```bash
   pip install fastapi uvicorn permitio
   ```

3. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

4. **Start the application:**
   ```bash
   uv run uvicorn main:app --reload
   ```

   Or using pip:
   ```bash
   uvicorn main:app --reload
   ```

The application will be available at `http://localhost:8000`

## API Endpoints

- `GET /` - Health check
- `POST /register` - Register a new user and assign Reader role
- `POST /posts` - Check if user can create posts
- `GET /docs` - Interactive API documentation (Swagger UI)

## Usage Examples

### Register a user:
```bash
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Check post creation permission:
```bash
curl -X POST http://localhost:8000/posts \
  -H "Content-Type: application/json" \
  -d '{
    "user": "user@example.com"
  }'
```

## Project Structure

- `main.py` - FastAPI application with routes and Permit integration
- `pyproject.toml` - Project configuration and dependencies
- `uv.lock` - Locked dependency versions (uv)

## Dependencies

- `fastapi` - Modern web framework
- `uvicorn` - ASGI server
- `permitio` - Official Permit.io Python SDK
- `pydantic` - Data validation (included with FastAPI)
