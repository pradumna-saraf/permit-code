# Gin (Go) Permit Demo

A Gin web framework application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Go 1.24.3+
- Git

## Setup

1. **Navigate to the Gin directory:**
   ```bash
   cd gin
   ```

2. **Download dependencies:**
   ```bash
   go mod download
   ```

3. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

4. **Run the application:**
   ```bash
   go run main.go
   ```

The application will be available at `http://localhost:8000`

## API Endpoints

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

- `main.go` - Main application file with Gin server setup
- `go.mod` - Go module definition and dependencies
- `go.sum` - Dependency checksums

## Dependencies

- `github.com/gin-gonic/gin` - HTTP web framework
- `github.com/permitio/permit-golang` - Official Permit.io Go SDK
- `github.com/joho/godotenv` - Environment variable loading
- `go.uber.org/zap` - Structured logging 