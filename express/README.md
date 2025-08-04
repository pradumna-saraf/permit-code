# Express.js Permit Demo

An Express.js application demonstrating Permit.io integration for authorization and access control.

## Prerequisites

- Node.js 18+ 
- npm or yarn

## Setup

1. **Navigate to the Express directory:**
   ```bash
   cd express
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Set environment variables:**
   ```bash
   export PERMIT_API_KEY="your_permit_api_key"
   export PDP_URL="http://localhost:7766"  # Optional, defaults to localhost:7766
   ```

4. **Start the application:**
   ```bash
   npm start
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

- `index.js` - Main application file with Express server setup
- `package.json` - Project dependencies and scripts
- `package-lock.json` - Locked dependency versions

## Dependencies

- `express` - Web framework
- `permitio` - Official Permit.io Node.js SDK
- `body-parser` - Request body parsing middleware
- `dotenv` - Environment variable management 