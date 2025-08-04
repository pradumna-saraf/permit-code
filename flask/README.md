# Flask Permit Demo

A Flask application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Python 3.8+
- pip
- Virtual environment (recommended)

## Setup

1. **Navigate to the Flask directory:**
   ```bash
   cd flask
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install flask permitio pydantic[email]
   ```

4. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

5. **Start the application:**
   ```bash
   python app.py
   ```

The application will be available at `http://localhost:8000`

## API Endpoints

- `GET /` - Health check
- `POST /register` - Register a new user and assign Reader role
- `POST /posts` - Check if user can create posts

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

- `app.py` - Main Flask application with routes and Permit integration
- `app/` - Application directory (if using Flask factory pattern)

## Dependencies

- `flask` - Lightweight web framework
- `permitio` - Official Permit.io Python SDK
- `pydantic[email]` - Data validation with email support 