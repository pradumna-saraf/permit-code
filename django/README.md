# Django Permit Demo

A Django application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Python 3.8+
- pip
- Virtual environment (recommended)

## Setup

1. **Navigate to the Django directory:**
   ```bash
   cd django
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django permitio pydantic[email] python-dotenv
   ```

4. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

5. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Start the development server:**
   ```bash
   python manage.py runserver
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

## Dependencies

- `django` - Web framework
- `permitio` - Official Permit.io Python SDK
- `pydantic[email]` - Data validation with email support
- `python-dotenv` - Environment variable management

## Project Structure

- `manage.py` - Django management script
- `permit_demo/` - Main Django project directory
  - `settings.py` - Django settings
  - `urls.py` - URL routing
  - `views.py` - View handlers 